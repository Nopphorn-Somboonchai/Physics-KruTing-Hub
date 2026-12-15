import argparse
import base64
import io
import os
import re
import sys
import time
from pathlib import Path
from typing import Iterable, Optional

import fitz  # PyMuPDF
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    OpenAI,
    RateLimitError,
)
from PIL import Image

# ป้องกัน UnicodeEncodeError บน Windows Console (CP874)
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_INPUT_FILE = "PhysicsBook6 Unit 20.pdf"
DEFAULT_GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
DEFAULT_GEMINI_MODEL = "gemini-3.5-flash-lite"
DEFAULT_DELAY_SECONDS = 5.0
DEFAULT_MAX_RETRIES = 4
MIN_TEXT_CHARS_PER_PAGE = 20

PHYSICS_OCR_PROMPT = """คุณคือผู้เชี่ยวชาญด้านการถอดความและแปลงเอกสารตำราเรียนฟิสิกส์ภาษาไทย (สสวท.) เป็น Markdown ที่ถูกต้องแม่นยำ

คำสั่งในการแปลงภาพหน้าหนังสือนี้เป็น Markdown:
1. ถอดข้อความภาษาไทยและภาษาอังกฤษทุกคำให้ครบถ้วนตามลำดับการอ่านที่ถูกต้อง (หากมีเลย์เอาต์ 2 คอลัมน์ หรือข้อความอยู่ข้างตาราง/กรอบ ให้จัดเรียงลำดับการอ่านให้ต่อเนื่องและไม่ปนบรรทัดกัน)
   - ตรวจสอบตัวเลขทศนิยม ค่าคงที่ เลขชี้กำลัง และคำศัพท์ฟิสิกส์ภาษาไทยทุกตัวอักษรอย่างเคร่งครัด ห้ามตกหล่นหรือสลับหลักเลข (เช่น `9.109390`, `นิวเคลียส`, `ดิวเทอเรียม`, `ดิวเทอรอน`)
2. จัดรูปแบบหัวข้อด้วย Markdown (`###`, `####`) และเน้นตัวหนา (`**...**`) ตามต้นฉบับ (ไม่ต้องใส่หัวข้อ `## Page ...` เอง เพราะระบบจะเติมให้อัตโนมัติ)
3. สมการทางฟิสิกส์ คณิตศาสตร์ หน่วย และสัญลักษณ์พิเศษ ให้เขียนเป็น LaTeX:
   - สมการในบรรทัดใช้ `$...$` และสมการแยกบรรทัดใช้ `$$...$$`
   - สัญลักษณ์นิวเคลียร์ที่มีเลขมวล/เลขอะตอมด้านซ้ายให้ใช้รูปแบบ เช่น `${}^{1}_{1}\\mathrm{H}$`, `${}^{2}_{1}\\mathrm{H}$`, `${}^{1}_{0}\\mathrm{n}$`, `${}^{0}_{-1}\\mathrm{e}$`, `${}^{235}_{92}\\mathrm{U}$`
   - สัญลักษณ์อนุภาค/กรีกและเลขยกกำลัง เช่น `$\\alpha$`, `$\\beta^+$`, `$\\beta^-$`, `$\\gamma$`, `$6.644657 \\times 10^{-27}\\,\\mathrm{kg}$`
4. ตารางทั้งหมดให้แปลงเป็น GitHub-Flavored Markdown Table (`| ... |`) ที่โครงสร้างสมบูรณ์ รักษาชื่อตารางและข้อมูลทุกช่องให้ครบ:
   - **ทุกแถวในตาราง (แถวหัวตาราง, แถวเส้นคั่น `| --- |`, และแถวข้อมูลทุกแถว) ต้องมีจำนวนคอลัมน์เท่ากันเสมอ**
   - หากตารางต้นฉบับมีหัวตารางผสานเซลล์หลายชั้น (merged header) ให้ยุบรวมเป็นหัวตาราง 1 แถวที่สื่อความหมายครบและมีจำนวนคอลัมน์เท่ากับแถวข้อมูล (เช่น `| สมบัติ | ชนิดของรังสี: แอลฟา | ชนิดของรังสี: บีตา | ชนิดของรังสี: แกมมา |`) ห้ามสร้างหัวตารางที่จำนวนคอลัมน์ไม่เท่ากับแถวข้อมูล
5. หากมีรูปภาพ แผนภาพ กราฟ หรือภาพประกอบที่มีความหมายต่อการเรียนรู้ ให้คงคำบรรยายใต้ภาพตามต้นฉบับ และสรุปองค์ประกอบสำคัญของภาพสั้นๆ ในรูปแบบ `> [ภาพประกอบ: ...]`
6. ความสะอาดของ Markdown:
   - ห้ามใช้ `&nbsp;` เพื่อทำย่อหน้า และห้ามใส่แท็ก `<br>` ลอยนอกตาราง ให้เว้นบรรทัดเป็นย่อหน้า Markdown ปกติ
   - ข้ามแถบหัวกระดาษ/ท้ายกระดาษตกแต่งที่ซ้ำกันทุกหน้า (เช่น แถบสีด้านบน `ฟิสิกส์ เล่ม 6 | บทที่ 20 | ...` และข้อความสถาบันขอบล่าง) แต่ให้คงเลขหน้าของหนังสือไว้บรรทัดบนสุดในรูปแบบ `<!-- หน้าหนังสือ: XXX -->` หากมองเห็นชัดเจน
7. ตอบกลับเฉพาะเนื้อหา Markdown เท่านั้น ห้ามเพิ่มคำอธิบายเพิ่มเติม และห้ามครอบคำตอบทั้งหมดด้วย ```markdown ... ```
"""

MIME_TYPE_BY_EXT = {
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "gif": "image/gif",
}


def load_dotenv_if_present(search_dirs: Iterable[Path]) -> None:
    """โหลดตัวแปรสภาพแวดล้อมจากไฟล์ .env อย่างง่าย (ไม่ทับค่าที่มีอยู่ในระบบแล้ว)"""
    for directory in search_dirs:
        env_path = directory / ".env"
        if not env_path.is_file():
            continue
        try:
            for raw_line in env_path.read_text(encoding="utf-8").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key:
                    os.environ.setdefault(key, value)
        except OSError:
            continue


def resolve_input_path(input_path: str | Path) -> Path:
    """หาไฟล์อินพุตจากพาธที่ระบุ (รองรับ fallback ไปยังโฟลเดอร์เดียวกับสคริปต์)"""
    candidate = Path(input_path)
    if candidate.exists() or candidate.is_absolute():
        return candidate
    script_candidate = Path(__file__).resolve().parent / candidate
    if script_candidate.exists():
        return script_candidate
    return candidate


def resolve_output_path(input_path: Path, output_path: Optional[str | Path]) -> Path:
    """คำนวณไฟล์เอาต์พุตอัตโนมัติจากชื่อไฟล์อินพุต เพื่อป้องกันการเขียนทับไฟล์เดิมอื่น"""
    if output_path is not None and str(output_path).strip():
        return Path(output_path)
    return input_path.with_suffix(".md")


def resolve_cache_dir(output_path: Path, cache_dir: Optional[str | Path]) -> Path:
    """กำหนดโฟลเดอร์เก็บ checkpoint ทีละหน้า"""
    if cache_dir is not None and str(cache_dir).strip():
        return Path(cache_dir)
    return output_path.parent / f".{output_path.stem}_ocr_cache"


def resolve_api_key(explicit_api_key: Optional[str]) -> Optional[str]:
    """ดึง Gemini API Key จากอาร์กิวเมนต์หรือ Environment Variable"""
    if explicit_api_key:
        return explicit_api_key.strip()
    return (
        os.environ.get("GEMINI_API_KEY")
        or os.environ.get("GOOGLE_API_KEY")
        or None
    )


def parse_page_selection(
    total_pages: int,
    pages_spec: Optional[str] = None,
    start_page: Optional[int] = None,
    end_page: Optional[int] = None,
) -> list[int]:
    """แปลงเงื่อนไขเลือกหน้า (1-indexed) เป็นรายการเลขหน้าที่เรียงลำดับแล้ว"""
    if pages_spec:
        selected: set[int] = set()
        for part in pages_spec.split(","):
            token = part.strip()
            if not token:
                continue
            if "-" in token:
                bounds = token.split("-", 1)
                start = int(bounds[0].strip())
                end = int(bounds[1].strip())
                if start > end:
                    raise ValueError(f"ช่วงหน้าไม่ถูกต้อง: '{token}'")
                selected.update(range(start, end + 1))
            else:
                selected.add(int(token))
        result = sorted(selected)
    else:
        s = start_page if start_page is not None else 1
        e = end_page if end_page is not None else total_pages
        if s > e:
            raise ValueError(f"start-page ({s}) ต้องไม่มากกว่า end-page ({e})")
        result = list(range(s, e + 1))

    invalid = [p for p in result if p < 1 or p > total_pages]
    if invalid:
        raise ValueError(
            f"เลขหน้าอยู่นอกช่วงเอกสาร (1-{total_pages}): {invalid[:10]}"
        )
    if not result:
        raise ValueError("ไม่มีหน้าที่ถูกเลือกสำหรับการแปลง")
    return result


def inspect_pdf(pdf_path: Path) -> dict:
    """ตรวจสอบจำนวนหน้าและสัดส่วนหน้าที่มีข้อความฝังอยู่ใน PDF"""
    with fitz.open(pdf_path) as doc:
        total_pages = len(doc)
        pages_with_text = 0
        pages_with_images = 0
        total_chars = 0
        for page in doc:
            text = page.get_text().strip()
            total_chars += len(text)
            if len(text) >= MIN_TEXT_CHARS_PER_PAGE:
                pages_with_text += 1
            if page.get_images():
                pages_with_images += 1
    return {
        "total_pages": total_pages,
        "pages_with_text": pages_with_text,
        "pages_with_images": pages_with_images,
        "total_chars": total_chars,
        "is_scanned": total_pages > 0 and (pages_with_text / total_pages) < 0.1,
    }


def extract_page_image_bytes(
    doc: fitz.Document, page_index: int, fallback_dpi: int = 150, max_dim: int = 2200
) -> tuple[bytes, str, tuple[int, int]]:
    """
    ดึงภาพ PNG/JPEG ต้นฉบับจากหน้า PDF โดยตรงเพื่อไม่ให้เกิดการ upscale เกินจำเป็น
    หากหน้ามีหลายภาพหรือมีเวกเตอร์ จะ fallback เป็นการ render หน้าด้วย PyMuPDF
    """
    page = doc[page_index]
    images = page.get_images(full=True)

    # Fast path: หน้าสแกนที่มีภาพเต็มหน้า 1 ภาพ (เช่น PhysicsBook6 Unit 20.pdf: 1393x1920 PNG)
    if len(images) == 1:
        xref = images[0][0]
        base = doc.extract_image(xref)
        if base and base.get("image"):
            ext = str(base.get("ext", "")).lower()
            raw_bytes: bytes = base["image"]
            width = int(base.get("width", 0))
            height = int(base.get("height", 0))
            if ext in MIME_TYPE_BY_EXT and width >= 400 and height >= 400:
                return raw_bytes, MIME_TYPE_BY_EXT[ext], (width, height)

            # หากเป็นฟอร์แมตภาพเฉพาะของ PDF (เช่น jpx/jb2) แปลงเป็น PNG ผ่าน Pillow
            try:
                with Image.open(io.BytesIO(raw_bytes)) as img:
                    if img.mode not in ("RGB", "L"):
                        img = img.convert("RGB")
                    buf = io.BytesIO()
                    img.save(buf, format="PNG")
                    return buf.getvalue(), "image/png", img.size
            except Exception:
                pass

    # Fallback: render หน้าด้วย PyMuPDF โดยคุมขนาดด้านยาวสุดไม่ให้เกิน max_dim
    scale = fallback_dpi / 72.0
    longest_pt = max(page.rect.width, page.rect.height, 1.0)
    if longest_pt * scale > max_dim:
        scale = max_dim / longest_pt
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    return pix.tobytes("png"), "image/png", (pix.width, pix.height)


def strip_markdown_code_fence(text: str) -> str:
    """ตัดกรอบ ```markdown ... ``` ชั้นนอกออกหากโมเดลเผลอหุ้มมา"""
    cleaned = text.strip()
    fence_match = re.match(
        r"^```(?:markdown|md)?[ \t]*\r?\n(.*?)\r?\n```[ \t]*$",
        cleaned,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if fence_match:
        return fence_match.group(1).strip()
    return cleaned


COMMON_THAI_OCR_FIXES: tuple[tuple[str, str], ...] = (
    ("กับมันตรังสี", "กัมมันตรังสี"),
    ("ไอโซโทปมันตรังสี", "ไอโซโทปกัมมันตรังสี"),
    ("ธาตุมันตรังสี", "ธาตุกัมมันตรังสี"),
    ("สารมันตรังสี", "สารกัมมันตรังสี"),
    ("ดิวิเทอเรียม", "ดิวเทอเรียม"),
    ("ดิวิเทอรอน", "ดิวเทอรอน"),
    ("ชื่อในเคลียส", "ชื่อนิวเคลียส"),
)


def clean_ocr_markdown(text: str) -> str:
    """ทำความสะอาดผลลัพธ์ Markdown (ตัด code fence, &nbsp; ย่อหน้า, <br> ลอย และแก้คำผิดซ้ำ)"""
    cleaned = strip_markdown_code_fence(text).replace("\r\n", "\n")
    cleaned_lines: list[str] = []
    for line in cleaned.split("\n"):
        # ตัด &nbsp; ที่ใช้ทำย่อหน้าหลอกต้นบรรทัด
        line = re.sub(r"^(?:&nbsp;|\u00a0)+", "", line)
        # ตัดบรรทัดที่มีแค่ <br> ลอยๆ นอกตาราง
        if re.fullmatch(r"\s*<br\s*/?>\s*", line, flags=re.IGNORECASE):
            cleaned_lines.append("")
        else:
            cleaned_lines.append(line)
    cleaned = "\n".join(cleaned_lines)
    for wrong, right in COMMON_THAI_OCR_FIXES:
        cleaned = cleaned.replace(wrong, right)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def ocr_image_with_gemini(
    client: OpenAI,
    model: str,
    image_bytes: bytes,
    mime_type: str,
    prompt: str = PHYSICS_OCR_PROMPT,
    max_retries: int = DEFAULT_MAX_RETRIES,
) -> str:
    """ส่งภาพ 1 หน้าไปยัง Gemini Vision API ผ่าน OpenAI-compatible client พร้อม retry + backoff"""
    b64_image = base64.b64encode(image_bytes).decode("ascii")
    data_uri = f"data:{mime_type};base64,{b64_image}"

    last_error: Optional[Exception] = None
    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                temperature=0.1,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": data_uri}},
                        ],
                    }
                ],
            )
            content = response.choices[0].message.content if response.choices else None
            if not content or not content.strip():
                raise ValueError("โมเดลคืนค่าข้อความว่างเปล่า")
            return clean_ocr_markdown(content)
        except (RateLimitError, APITimeoutError, APIConnectionError, APIStatusError, ValueError) as exc:
            last_error = exc
            # หยุดทันทีหากเป็นข้อผิดพลาดสิทธิ์หรือคำขอผิดรูปแบบที่ไม่ควร retry (เช่น 400, 401, 403, 404)
            if isinstance(exc, APIStatusError) and exc.status_code in (400, 401, 403, 404):
                raise
            if attempt >= max_retries:
                break
            base_wait = 5.0 if isinstance(exc, RateLimitError) else 2.0
            wait_seconds = base_wait * (2 ** (attempt - 1))
            print(
                f"   [Retry {attempt}/{max_retries - 1}] พบข้อผิดพลาด ({type(exc).__name__}): {exc}\n"
                f"   รอ {wait_seconds:.1f} วินาทีแล้วลองใหม่...",
                file=sys.stderr,
                flush=True,
            )
            time.sleep(wait_seconds)

    raise RuntimeError(f"OCR ล้มเหลวหลังลองซ้ำ {max_retries} ครั้ง: {last_error}") from last_error


def atomic_write_text(path: Path, content: str) -> None:
    """เขียนไฟล์อย่างปลอดภัย (เขียนไฟล์ชั่วคราวก่อนแล้วสลับชื่อ)"""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(content, encoding="utf-8")
    tmp_path.replace(path)


def assemble_markdown_from_cache(
    selected_pages: list[int], cache_dir: Path, output_path: Path
) -> tuple[int, list[int]]:
    """รวมไฟล์แคชทีละหน้าให้เป็นไฟล์ .md ปลายทาง"""
    sections: list[str] = []
    written_pages = 0
    missing_pages: list[int] = []

    for page_num in selected_pages:
        page_cache = cache_dir / f"page_{page_num:04d}.md"
        if page_cache.is_file():
            page_text = page_cache.read_text(encoding="utf-8").strip()
            if page_text:
                sections.append(f"## Page {page_num}\n\n{page_text}")
                written_pages += 1
                continue
        missing_pages.append(page_num)

    if sections:
        atomic_write_text(output_path, "\n\n".join(sections) + "\n")
    return written_pages, missing_pages


def convert_text_pdf_with_markitdown(input_path: Path, output_path: Path) -> None:
    """เส้นทางเดิมสำหรับ PDF ที่มี Text Layer อยู่แล้ว (ใช้ MarkItDown)"""
    from markitdown import MarkItDown

    print("โหมดการทำงาน: MarkItDown (ตรวจพบ Text Layer ใน PDF)", flush=True)
    md = MarkItDown(enable_plugins=True)
    result = md.convert(str(input_path))
    text_content = (result.text_content or "").strip()
    if not text_content:
        raise RuntimeError(
            "MarkItDown แปลงไฟล์แล้วไม่ได้ข้อความ แนะนำให้รันใหม่ด้วย --mode ocr"
        )
    atomic_write_text(output_path, text_content + "\n")


def convert_pdf_to_md(
    input_path: str | Path = DEFAULT_INPUT_FILE,
    output_path: Optional[str | Path] = None,
    *,
    mode: str = "auto",
    model: Optional[str] = None,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    pages_spec: Optional[str] = None,
    start_page: Optional[int] = None,
    end_page: Optional[int] = None,
    resume: bool = True,
    cache_dir: Optional[str | Path] = None,
    delay_seconds: float = DEFAULT_DELAY_SECONDS,
    max_retries: int = DEFAULT_MAX_RETRIES,
    dry_run: bool = False,
) -> int:
    load_dotenv_if_present([Path.cwd(), Path(__file__).resolve().parent])

    resolved_model = (model or os.environ.get("GEMINI_MODEL") or DEFAULT_GEMINI_MODEL).strip()
    resolved_base_url = (
        base_url or os.environ.get("GEMINI_BASE_URL") or DEFAULT_GEMINI_BASE_URL
    ).strip()

    src_path = resolve_input_path(input_path)
    if not src_path.is_file():
        print(f"Error: ไม่พบไฟล์ '{src_path}'", file=sys.stderr)
        return 1

    dst_path = resolve_output_path(src_path, output_path)
    checkpoint_dir = resolve_cache_dir(dst_path, cache_dir)

    pdf_info = inspect_pdf(src_path)
    total_pages = pdf_info["total_pages"]
    selected_pages = parse_page_selection(
        total_pages,
        pages_spec=pages_spec,
        start_page=start_page,
        end_page=end_page,
    )

    if mode == "auto":
        effective_mode = "ocr" if pdf_info["is_scanned"] else "text"
    else:
        effective_mode = mode

    resolved_key = resolve_api_key(api_key)

    print("=" * 64)
    print(f"ไฟล์ต้นฉบับ  : {src_path} ({src_path.stat().st_size / (1024 * 1024):.2f} MB)")
    print(f"ไฟล์ปลายทาง : {dst_path}")
    print(
        f"โครงสร้าง PDF: {total_pages} หน้า "
        f"(มีข้อความ {pdf_info['pages_with_text']} หน้า, มีภาพ {pdf_info['pages_with_images']} หน้า)"
    )
    print(f"โหมดที่เลือก : {effective_mode.upper()} (ตั้งค่า: {mode})")
    if effective_mode == "ocr":
        cached_count = sum(
            1
            for p in selected_pages
            if (checkpoint_dir / f"page_{p:04d}.md").is_file()
            and (checkpoint_dir / f"page_{p:04d}.md").stat().st_size > 0
        )
        is_contiguous = selected_pages == list(
            range(selected_pages[0], selected_pages[-1] + 1)
        )
        if is_contiguous and len(selected_pages) > 1:
            pages_label = f"{selected_pages[0]}..{selected_pages[-1]}"
        elif len(selected_pages) <= 10:
            pages_label = ", ".join(str(p) for p in selected_pages)
        else:
            head = ", ".join(str(p) for p in selected_pages[:5])
            pages_label = f"{head}, ... ({selected_pages[-1]})"
        print(f"โมเดล OCR    : {resolved_model}")
        print(f"Endpoint     : {resolved_base_url}")
        print(f"หน้าที่เลือก : {len(selected_pages)} หน้า ({pages_label})")
        print(f"โฟลเดอร์แคช  : {checkpoint_dir} (มีแคชแล้ว {cached_count}/{len(selected_pages)} หน้า, resume={resume})")
        print(f"API Key      : {'พร้อมใช้งาน' if resolved_key else 'ยังไม่พบ (ต้องตั้ง GEMINI_API_KEY)'}")
    print("=" * 64, flush=True)

    if dry_run:
        print("จบการทำงานโหมด --dry-run (ไม่ได้เรียก API และไม่ได้เขียนไฟล์)")
        return 0

    start_time = time.time()

    if effective_mode == "text":
        convert_text_pdf_with_markitdown(src_path, dst_path)
        elapsed = time.time() - start_time
        size_kb = dst_path.stat().st_size / 1024
        print(f"แปลงไฟล์เสร็จสมบูรณ์! ใช้เวลา {elapsed:.2f} วินาที -> {dst_path} ({size_kb:.1f} KB)")
        return 0

    # โหมด OCR (PyMuPDF + Gemini Vision API)
    if not resolved_key:
        print(
            "Error: ไม่พบ Gemini API Key\n"
            "กรุณาตั้งค่าอย่างใดอย่างหนึ่งก่อนรัน:\n"
            '  PowerShell: $env:GEMINI_API_KEY="YOUR_API_KEY"\n'
            "  หรือสร้างไฟล์ .env ในโฟลเดอร์โปรเจกต์ที่มีบรรทัด GEMINI_API_KEY=YOUR_API_KEY\n"
            "  หรือส่งผ่านอาร์กิวเมนต์ --api-key YOUR_API_KEY",
            file=sys.stderr,
        )
        return 1

    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    client = OpenAI(api_key=resolved_key, base_url=resolved_base_url, timeout=120.0)

    newly_processed = 0
    skipped_cached = 0
    failed_pages: list[int] = []
    interrupted = False

    with fitz.open(src_path) as doc:
        total_selected = len(selected_pages)
        try:
            for idx, page_num in enumerate(selected_pages, start=1):
                page_cache = checkpoint_dir / f"page_{page_num:04d}.md"

                if resume and page_cache.is_file() and page_cache.stat().st_size > 0:
                    skipped_cached += 1
                    print(
                        f"[{idx}/{total_selected}] หน้า {page_num}: ข้าม (โหลดจากแคช)",
                        flush=True,
                    )
                    continue

                page_start = time.time()
                try:
                    img_bytes, mime_type, (w, h) = extract_page_image_bytes(
                        doc, page_num - 1
                    )
                    print(
                        f"[{idx}/{total_selected}] หน้า {page_num}: กำลังส่งภาพ {w}x{h} ({len(img_bytes) / 1024:.0f} KB) ไปยัง {resolved_model}...",
                        flush=True,
                    )
                    page_md = ocr_image_with_gemini(
                        client=client,
                        model=resolved_model,
                        image_bytes=img_bytes,
                        mime_type=mime_type,
                        max_retries=max_retries,
                    )
                    atomic_write_text(page_cache, page_md + "\n")
                    newly_processed += 1
                    page_elapsed = time.time() - page_start
                    print(
                        f"   -> สำเร็จ ({len(page_md)} ตัวอักษร, {page_elapsed:.1f} วินาที)",
                        flush=True,
                    )
                except KeyboardInterrupt:
                    raise
                except Exception as exc:
                    failed_pages.append(page_num)
                    print(
                        f"   -> ล้มเหลวที่หน้า {page_num}: {exc}",
                        file=sys.stderr,
                        flush=True,
                    )
                    # หาก API Key ผิดหรือไม่ได้รับสิทธิ์ ให้หยุดทันทีเพื่อไม่ให้เสียเวลาวนทุกหน้า
                    if isinstance(exc, APIStatusError) and (
                        exc.status_code in (401, 403)
                        or (exc.status_code == 400 and "api key" in str(exc).lower())
                    ):
                        print(
                            "หยุดการทำงานทันทีเนื่องจาก API Key ไม่ถูกต้องหรือไม่มีสิทธิ์เข้าถึง",
                            file=sys.stderr,
                        )
                        break

                if delay_seconds > 0 and idx < total_selected:
                    time.sleep(delay_seconds)
        except KeyboardInterrupt:
            interrupted = True
            print(
                "\nได้รับคำสั่งหยุด (Ctrl+C) — กำลังรวมหน้าที่แปลงเสร็จแล้วบันทึกลงไฟล์ปลายทาง...",
                file=sys.stderr,
                flush=True,
            )

    written_pages, missing_pages = assemble_markdown_from_cache(
        selected_pages, checkpoint_dir, dst_path
    )
    elapsed = time.time() - start_time

    print("\n" + "=" * 64)
    if written_pages > 0 and dst_path.is_file():
        size_kb = dst_path.stat().st_size / 1024
        print(f"บันทึกไฟล์แล้ว: {dst_path} ({size_kb:.1f} KB, {written_pages}/{len(selected_pages)} หน้า)")
    else:
        print("ยังไม่มีหน้าที่แปลงสำเร็จ จึงยังไม่ได้สร้างไฟล์ปลายทาง", file=sys.stderr)

    print(
        f"สรุป: แปลงใหม่ {newly_processed} หน้า | ใช้แคช {skipped_cached} หน้า | "
        f"ล้มเหลว/ยังไม่เสร็จ {len(missing_pages)} หน้า | ใช้เวลา {elapsed:.1f} วินาที"
    )
    if missing_pages:
        preview = ", ".join(str(p) for p in missing_pages[:15])
        suffix = " ..." if len(missing_pages) > 15 else ""
        print(f"หน้าที่ยังไม่สำเร็จ: {preview}{suffix}", file=sys.stderr)
        print(
            "สามารถรันคำสั่งเดิมซ้ำได้ทันที ระบบจะทำต่อเฉพาะหน้าที่ยังไม่เสร็จ (--resume เปิดเป็นค่าเริ่มต้น)",
            file=sys.stderr,
        )
    print("=" * 64)

    if interrupted or failed_pages or missing_pages:
        return 1
    return 0


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "แปลงไฟล์ PDF เป็น Markdown (Hybrid: ใช้ MarkItDown สำหรับ Text PDF "
            "และใช้ PyMuPDF + Gemini Vision OCR พร้อม checkpoint/resume สำหรับ Scanned PDF)"
        )
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        default=DEFAULT_INPUT_FILE,
        help=f"พาธไฟล์ PDF ต้นฉบับ (ค่าเริ่มต้น: '{DEFAULT_INPUT_FILE}')",
    )
    parser.add_argument(
        "output_file",
        nargs="?",
        default=None,
        help="พาธไฟล์ .md ปลายทาง (ค่าเริ่มต้น: ใช้ชื่อเดียวกับไฟล์ต้นฉบับแล้วเปลี่ยนนามสกุลเป็น .md)",
    )
    parser.add_argument(
        "--mode",
        choices=["auto", "ocr", "text"],
        default="auto",
        help="โหมดการแปลง: auto (ตรวจจับอัตโนมัติ), ocr (บังคับ Gemini Vision), text (บังคับ MarkItDown)",
    )
    parser.add_argument(
        "--model",
        default=None,
        help=f"ชื่อโมเดล Gemini Vision (ค่าเริ่มต้น: GEMINI_MODEL หรือ {DEFAULT_GEMINI_MODEL})",
    )
    parser.add_argument(
        "--base-url",
        default=None,
        help="OpenAI-compatible Base URL ของ Gemini API (ค่าเริ่มต้น: GEMINI_BASE_URL หรือ endpoint มาตรฐานของ Gemini)",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="Gemini API Key (หากไม่ระบุจะอ่านจาก GEMINI_API_KEY หรือ GOOGLE_API_KEY หรือไฟล์ .env)",
    )
    parser.add_argument(
        "--pages",
        default=None,
        help="ระบุเฉพาะหน้าที่ต้องการ เช่น '1,10,26' หรือ '1-5,10' (1-indexed)",
    )
    parser.add_argument(
        "--start-page",
        type=int,
        default=None,
        help="หน้าเริ่มต้น (1-indexed, ใช้เมื่อไม่ได้ระบุ --pages)",
    )
    parser.add_argument(
        "--end-page",
        type=int,
        default=None,
        help="หน้าสิ้นสุด (1-indexed, ใช้เมื่อไม่ได้ระบุ --pages)",
    )
    parser.add_argument(
        "--resume",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="ข้ามหน้าที่เคยแปลงเก็บไว้ในแคชแล้ว (ค่าเริ่มต้น: เปิด, ใช้ --no-resume เพื่อบังคับแปลงใหม่)",
    )
    parser.add_argument(
        "--cache-dir",
        default=None,
        help="โฟลเดอร์เก็บแคช checkpoint ทีละหน้า",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=DEFAULT_DELAY_SECONDS,
        help=f"หน่วงเวลาระหว่างการเรียก API แต่ละหน้าเป็นวินาที (ค่าเริ่มต้น: {DEFAULT_DELAY_SECONDS})",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=DEFAULT_MAX_RETRIES,
        help=f"จำนวนครั้งสูงสุดในการลองใหม่เมื่อ API เกิดข้อผิดพลาด (ค่าเริ่มต้น: {DEFAULT_MAX_RETRIES})",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="ตรวจสอบโครงสร้าง PDF, พาธปลายทาง และสถานะแคชโดยไม่เรียก API และไม่เขียนไฟล์",
    )
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    try:
        return convert_pdf_to_md(
            input_path=args.input_file,
            output_path=args.output_file,
            mode=args.mode,
            model=args.model,
            base_url=args.base_url,
            api_key=args.api_key,
            pages_spec=args.pages,
            start_page=args.start_page,
            end_page=args.end_page,
            resume=args.resume,
            cache_dir=args.cache_dir,
            delay_seconds=args.delay,
            max_retries=args.max_retries,
            dry_run=args.dry_run,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
