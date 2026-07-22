import sys
import os
import time
from markitdown import MarkItDown

# ป้องกัน UnicodeEncodeError บน Windows Console (CP874)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

def convert_pdf_to_md(input_path="PhysicsBook6.pdf", output_path="PhysicsBook6.md"):
    if not os.path.exists(input_path):
        print(f"Error: ไม่พบไฟล์ '{input_path}'")
        return

    print(f"กำลังเริ่มแปลงไฟล์: {input_path} -> {output_path} ...")
    start_time = time.time()
    
    # 1. เปิดใช้งานระบบปลั๊กอิน
    md = MarkItDown(enable_plugins=True)
    
    # 2. แปลงไฟล์
    result = md.convert(input_path)
    
    # 3. บันทึกไฟล์ UTF-8
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result.text_content)
        
    elapsed = time.time() - start_time
    file_size_kb = os.path.getsize(output_path) / 1024
    print("แปลงไฟล์เสร็จสมบูรณ์!")
    print(f"ใช้เวลา: {elapsed:.2f} วินาที")
    print(f"บันทึกที่: {output_path} ({file_size_kb:.1f} KB)")

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "PhysicsBook6.pdf"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "PhysicsBook6.md"
    convert_pdf_to_md(input_file, output_file)
