# ⚛️ Physics KruTing Hub (PHYSICS M.6)

<p align="center">
  <b>ศูนย์รวมและระบบบริหารจัดการลิงก์สื่อการเรียนรู้ฟิสิกส์ มัธยมศึกษาปีที่ 6 (เล่ม 5 และ เล่ม 6 : บทที่ 15-20) เชิงโต้ตอบ</b>
  <br>
  พัฒนาขึ้นตามหลักสูตร สสวท. ในสไตล์ <b>Cyberpunk & Luxury Aesthetics</b> พร้อมระบบ Real-time Database และ PWA
</p>

<p align="center">
  <a href="https://github.com/Nopphorn-Somboonchai/physics-kruting-hub"><img src="https://img.shields.io/github/stars/Nopphorn-Somboonchai/physics-kruting-hub?style=social" alt="Stars"></a>
  <img src="https://img.shields.io/badge/Status-Online%20%26%20Realtime-brightgreen" alt="Status">
  <img src="https://img.shields.io/badge/Modules-Ch%2015--20%20(Book%205%20%26%206)-purple" alt="Modules">
  <img src="https://img.shields.io/badge/Platform-PWA%20Ready-blue" alt="Platform">
  <img src="https://img.shields.io/badge/Database-Firebase%20Firestore-FFCA28" alt="Firebase">
  <img src="https://img.shields.io/badge/UI%20Style-Cyberpunk%20%26%20Luxury-ff00ff" alt="UI Style">
</p>

---

## 🧭 สารบัญ (Table of Contents / Navigation)

*   [🚀 คุณสมบัติเด่นและระบบทำงานจริง (Features & Systems)](#features)
*   [🛠️ เทคโนโลยีที่ใช้ในระบบจริง (Technology Stack)](#tech-stack)
*   [📚 การจัดหมวดหมู่และบทเรียน (Categorized Modules: Ch 15-20)](#learning-modules)
    *   [📘 ม.6 เล่ม 5 (บทที่ 15 - 17) — ✅ Status: Completed](#book-5)
    *   [📙 ม.6 เล่ม 6 (บทที่ 18 - 20) — 🆕 Status: Added / In Development](#book-6)
*   [🔒 ระบบผู้ดูแลระบบ (Admin Management System)](#admin-system)
*   [📱 คุณสมบัติ PWA & Offline Support](#pwa-features)
*   [📋 รูปแบบบทเรียนมาตรฐาน (Standard Learning Template)](#standard-template)
*   [📁 โครงสร้างโปรเจกต์ (Project Structure)](#project-structure)
*   [⚙️ การติดตั้งและเปิดใช้งาน (Installation & Setup)](#installation)
*   [📄 เครื่องมือแปลง PDF เป็น Markdown (`markitdown_operater.py`)](#pdf-to-markdown)
*   [🗺️ แผนการพัฒนาโปรเจกต์ (Project Roadmap)](#roadmap)
*   [🎯 เป้าหมายหลัก (Final Goal)](#final-goal)
*   [✍️ ผู้พัฒนา (Author Info)](#author)

---

## <a id="features"></a>🚀 คุณสมบัติเด่นและระบบทำงานจริง (Features & Systems)

### 🎨 Cyberpunk & Luxury UI/UX Design
*   **Visual Aesthetics:** ออกแบบในสไตล์ **Cyberpunk & Luxury** ใช้โทนสีมืด (Dark Mode: `#050505`) ผสมผสาน Neon Glows (Neon Blue `#00f3ff`, Neon Pink `#ff00ff`, Luxury Gold `#ffd700`, Neon Red `#ff3333`)
*   **Glassmorphism & Micro-animations:** การ์ดแผงกระจกโปร่งแสง (`glass-panel`) พร้อม Effect Hover, Scale, Glow และ Pulse
*   **Modern Typography:** ใช้งานฟอนต์ Google Fonts 3 ตระกูล ได้แก่ `Orbitron` (สไตล์ Futuristic/Cyberpunk), `Rajdhani` (เน้นความคมชัดโมเดิร์น), และ `Sarabun` (เนื้อหาภาษาไทย)

### ⚡ Real-time Data Synchronization
*   **Firebase Firestore Snapshot:** ดึงและอัปเดตข้อมูลลิงก์สื่อการเรียนรู้แบบ Real-time ทันทีที่มีการเปลี่ยนแปลงในระบบด้วย `onSnapshot`
*   **Automatic Order & Timestamp Sorting:** เรียงลำดับแสดงผลการ์ดตามฟิลด์ `order` และเวลาสร้าง `createdAt`
*   **Dynamic Domain Icon Detection:** ตรวจสอบโดเมนของ URL อัตโนมัติ เพื่อแสดงไอคอนแบรนด์ (Google, YouTube, Facebook, Twitter/X, Instagram, GitHub, Netflix, Stack Overflow ฯลฯ)

---

## <a id="tech-stack"></a>🛠️ เทคโนโลยีที่ใช้ในระบบจริง (Technology Stack)

| เลเยอร์ (Layer) | เทคโนโลยีที่ใช้ (Technologies) | รายละเอียดการใช้งานจริงใน `index.html` |
| :--- | :--- | :--- |
| **Frontend UI** | ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38BDF8?style=flat-square&logo=tailwind-css&logoColor=white) ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white) ![JavaScript](https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=flat-square&logo=javascript&logoColor=black) | โครงสร้าง HTML5, ES6 Modules (Vanilla JS), Tailwind CSS CDN, FontAwesome 6.4.0 |
| **Design System** | ![Google Fonts](https://img.shields.io/badge/Google_Fonts-4285F4?style=flat-square&logo=google&logoColor=white) | ใช้ฟอนต์ Orbitron, Rajdhani, Sarabun ร่วมกับ Custom Cyberpunk Glassmorphism Styles |
| **Backend & Database** | ![Firebase](https://img.shields.io/badge/Firebase_v10-FFCA28?style=flat-square&logo=firebase&logoColor=black) ![Firestore](https://img.shields.io/badge/Firestore-FFCA28?style=flat-square&logo=firebase&logoColor=black) | **Firestore Database** สำหรับจัดเก็บข้อมูลลิงก์คอลเลกชัน `links` และ **Firebase Authentication** สำหรับ Admin Login |
| **PWA & Offline** | ![Service Worker](https://img.shields.io/badge/Service_Worker-4285F4?style=flat-square&logo=pwa&logoColor=white) ![Manifest](https://img.shields.io/badge/Web_Manifest-000000?style=flat-square&logo=json&logoColor=white) | `manifest.json` สำหรับติดตั้งบนสมาร์ทโฟน/พีซี และ `sw.js` (Cache Version: `physics-hub-v1`) สำหรับ Offline Mode |
| **PDF → Markdown Pipeline** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini_Vision_API-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) | `markitdown_operater.py` แบบ Hybrid (`MarkItDown` + `PyMuPDF` + `Gemini Vision` ผ่าน `openai` SDK) รองรับทั้ง Text PDF และ Scanned PDF พร้อม LaTeX & Checkpoint/Resume |

---

## <a id="learning-modules"></a>📚 การจัดหมวดหมู่และบทเรียน (Categorized Modules: Ch 15-20)

ครอบคลุมเนื้อหาหลักสูตรฟิสิกส์ มัธยมศึกษาปีที่ 6 สสวท. ทั้งหมด 6 บทเรียน (เล่ม 5 และ เล่ม 6):

```
┌──────────────────────────────────────────────────────────────────────────┐
│                    PHYSICS KRUTING HUB (PHYSICS M.6)                     │
├──────────────────────────────────────────────────────────────────────────┤
│ 📘 ม.6 เล่ม 5 (✅ Completed)                                              │
│   ├── 🔹 บทที่ 15 แม่เหล็กและไฟฟ้า   [Category: School Work | Icon: EM.png]    │
│   ├── 🔸 บทที่ 16 ความร้อนและแก๊ส     [Category: My Work     | Icon: thermal.png]│
│   └── 🔻 บทที่ 17 ของแข็งและของไหล   [Category: Dev Zone    | Icon: solid.png]  │
│                                                                          │
│ 📙 ม.6 เล่ม 6 (✅ Integrated / 🚀 Ready for Content)                     │
│   ├── ⚡ บทที่ 18 คลื่นแม่เหล็กไฟฟ้า  [Category: Chapter 18 | Icon: wave.png]   │
│   ├── ⚛️ บทที่ 19 ฟิสิกส์อะตอม        [Category: Chapter 19 | Icon: atom.png]   │
│   └── ☢️ บทที่ 20 ฟิสิกส์นิวเคลียร์ฯ   [Category: Chapter 20 | Icon: nuclear.png]│
└──────────────────────────────────────────────────────────────────────────┘
```

### <a id="book-5"></a>📘 มัธยมศึกษาปีที่ 6 เล่ม 5 (Status: ✅ Completed / เสร็จสมบูรณ์แล้ว)

| รหัสหมวดหมู่ / บทเรียน | หัวข้อบทเรียนหลัก | ไอคอน & โทนสี | สาระและหัวข้อย่อย |
| :--- | :--- | :--- | :--- |
| **`School Work`**<br>**บทที่ 15** | **แม่เหล็กและไฟฟ้า** | 🖼️ `picture/EM.png`<br>🔹 Neon Blue (`#00f3ff`) | <ul><li>15.1 สนามแม่เหล็ก</li><li>15.2 แรงแม่เหล็ก</li><li>15.3 โมเมนต์ของแรงคู่ควบ</li><li>15.4 กระแสไฟฟ้าเหนี่ยวนำและอีเอ็มเอฟเหนี่ยวนำ</li><li>15.5 ไฟฟ้ากระแสสลับ</li></ul> |
| **`My Work`**<br>**บทที่ 16** | **ความร้อนและแก๊ส** | 🖼️ `picture/thermal.png`<br>🔸 Luxury Gold (`#ffd700`) | <ul><li>16.1 ความร้อน (ความจุความร้อน, ความร้อนจำเพาะ, ความร้อนแฝง)</li><li>16.2 แก๊สอุดมคติ (กฎของแก๊สอุดมคติ)</li><li>16.3 ทฤษฎีจลน์ของแก๊ส (ความดัน, อัตราเร็ว RMS, พลังงานจลน์เฉลี่ย)</li><li>16.4 กฎข้อที่ 1 อุณหพลศาสตร์ (พลังงานภายในระบบ, งานโดยแก๊ส)</li></ul> |
| **`Dev Zone`**<br>**บทที่ 17** | **ของแข็งและของไหล** | 🖼️ `picture/solid.png`<br>🔻 Neon Red (`#ff3333`) | <ul><li>17.1 ของแข็งและสภาพยืดหยุ่น (ความเค้น, ความเครียด, มอดุลัสของยัง)</li><li>17.2 ของไหลสถิต (ความดัน, แรงพยุง, ความตึงผิว, ความหนืด)</li><li>17.3 พลศาสตร์ของของไหล (สมการความต่อเนื่อง, สมการแบร์นูลี)</li></ul> |

---

### <a id="book-6"></a>📙 มัธยมศึกษาปีที่ 6 เล่ม 6 (Status: ✅ Integrated with Hub & Admin System)

| รหัสหมวดหมู่ / บทเรียน | หัวข้อบทเรียนหลัก | ไอคอน & โทนสี | สาระสำคัญและหัวข้อย่อยที่ครอบคลุม |
| :--- | :--- | :--- | :--- |
| **`Chapter 18`**<br>**บทที่ 18** | **คลื่นแม่เหล็กไฟฟ้า**<br>*(Electromagnetic Waves)* | 🖼️ `picture/wave.png`<br>🟣 Neon Violet (`#b026ff`) | <ul><li><b>18.1 การเกิดคลื่นแม่เหล็กไฟฟ้า:</b> แนวคิดของแมกซ์เวลล์และการทดลองของเฮิรตซ์</li><li><b>18.2 สเปกตรัมของคลื่นแม่เหล็กไฟฟ้า:</b> คลื่นวิทยุ, ไมโครเวฟ, อินฟราเรด, แสง, อัลตราไวโอเลต, รังสีเอกซ์, รังสีแกมมา</li><li><b>18.3 โพลาไรเซชันของคลื่นแม่เหล็กไฟฟ้า:</b> แสงไม่โพลาไรส์, แสงโพลาไรส์เชิงเส้น, แผ่นโพลารอยด์</li><li><b>18.4 การประยุกต์ใช้คลื่นแม่เหล็กไฟฟ้า:</b> เครื่องฉายรังสีเอกซ์, CT Scan, รีโมทคอนโทรล, GPS, MRI</li><li><b>18.5 การสื่อสารโดยอาศัยคลื่นแม่เหล็กไฟฟ้า:</b> การสื่อสารด้วยคลื่นวิทยุ/ไมโครเวฟ/แสง, สัญญาณแอนะล็อกและดิจิทัล</li></ul> |
| **`Chapter 19`**<br>**บทที่ 19** | **ฟิสิกส์อะตอม**<br>*(Atomic Physics)* | 🖼️ `picture/atom.png`<br>🟢 Quantum Emerald (`#00ff9d`) | <ul><li><b>19.1 สมมติฐานของพลังค์และทฤษฎีอะตอมของโบร์:</b> การแผ่รังสีของวัตถุดำ, ทฤษฎีอะตอมของโบร์, เส้นสเปกตรัมของอะตอมไฮโดรเจน</li><li><b>19.2 ปรากฏการณ์โฟโตอิเล็กทริก:</b> ควอนตัมของแสงและโฟตอน, ฟังก์ชันงาน, พลังงานจลน์สูงสุดของโฟโตอิเล็กตรอน</li><li><b>19.3 ทวิภาวะของคลื่นและอนุภาค:</b> สมมติฐานของเดอบรอยล์, ความยาวคลื่นเดอบรอยล์, กลศาสตร์ควอนตัมและการประยุกต์ใช้</li></ul> |
| **`Chapter 20`**<br>**บทที่ 20** | **ฟิสิกส์นิวเคลียร์และฟิสิกส์อนุภาค**<br>*(Nuclear and Particle Physics)* | 🖼️ `picture/nuclear.png`<br>🟠 Hazard Amber (`#ff9900`) | <ul><li><b>20.1 เสถียรภาพของนิวเคลียส:</b> แรงนิวเคลียร์, พลังงานยึดเหนี่ยว (Binding Energy)</li><li><b>20.2 กัมมันตภาพรังสี:</b> รังสีแอลฟา บีตา แกมมา, สมการการสลายตัว, กัมมันตภาพ, ครึ่งชีวิต (Half-life)</li><li><b>20.3 ปฏิกิริยานิวเคลียร์และพลังงานนิวเคลียร์:</b> ปฏิกิริยาฟิชชัน (Fission), ฟิวชัน (Fusion), การคำนวณพลังงานนิวเคลียร์</li><li><b>20.4 ประโยชน์และการป้องกันอันตรายจากรังสี:</b> การประยุกต์ใช้ประโยชน์ทางการแพทย์/เกษตร/อุตสาหกรรม, รังสีในธรรมชาติ</li><li><b>20.5 ฟิสิกส์อนุภาค:</b> อนุภาคพื้นฐาน, แบบจำลองมาตรฐาน (Standard Model), ประโยชน์จากการวิจัยฟิสิกส์อนุภาค</li></ul> |

---

## <a id="admin-system"></a>🔒 ระบบผู้ดูแลระบบ (Admin Management System)

ระบบมีส่วนจัดการข้อมูลแบบครบวงจรสำหรับผู้ดูแลระบบ (Admin Portal):

1.  **Authentication Control (ระบบเข้าสู่ระบบ):**
    *   เข้าสู่ระบบผ่าน Firebase Auth (`signInWithEmailAndPassword`)
    *   รองรับการใส่เฉพาะชื่อผู้ใช้ โดยระบบจะต่อท้าย `@hongson.ac.th` ให้อัตโนมัติ
2.  **Node Injector (เพิ่มลิงก์ใหม่):**
    *   เพิ่มชื่อสื่อ (Web Name), URL ปลายทาง, เลือกหมวดหมู่บทเรียน, กำหนดลำดับ (Order) และตั้งค่าเปิด/ปิดการแสดงผลสาธารณะ
3.  **Real-time Order Swapping (ย้ายลำดับขึ้น-ลง):**
    *   ปุ่มลูกศรย้ายขึ้น/ลง (`moveLink`) เพื่อสลับลำดับการแสดงผลการ์ดใน Firestore แบบ Real-time
4.  **Visibility Control (ซ่อน/แสดงผล):**
    *   สวิตช์เปิด-ปิดสถานะ `visible` ของการ์ด หากถูกซ่อน ผู้เรียนทั่วไปจะไม่เห็น แต่ Admin จะเห็นป้าย **`HIDDEN`** โปร่งแสง
5.  **Edit & Delete Nodes (แก้ไขและลบ):**
    *   Modal สำหรับแก้ไขข้อมูลเดิม และปุ่มยืนยันลบข้อมูลออกจาก Firestore

---

## <a id="pwa-features"></a>📱 คุณสมบัติ PWA & Offline Support

*   **PWA Standalone Display:** รองรับการติดตั้งลงใน Android, iOS และ Desktop เสมือนแอปพลิเคชันเนทีฟ
*   **Service Worker Strategy (`sw.js`):**
    *   ใช้กลยุทธ์ **Network First** พร้อมสลับเป็น **Cache Fallback** เมื่อไม่มีสัญญาณอินเทอร์เน็ต
    *   พรีแคชไฟล์หลักของระบบ: `index.html`, `manifest.json`, และรูปภาพไอคอนทั้งหมดในโฟลเดอร์ `picture/`
*   **iOS Safe Area Support:** รองรับขอบหน้าจอทรงหยดน้ำและรอยบากของ iPhone/iPad ทั้งส่วน Header และ Footer

---

## <a id="standard-template"></a>📋 รูปแบบบทเรียนมาตรฐาน (Standard Learning Template)

แต่ละสื่อการเรียนรู้ย่อยในระบบถูกออกแบบโครงสร้างมาตรฐาน 10 ส่วน:

1.  **Hero Section** – ส่วนต้อนรับและชื่อบทเรียน
2.  **จุดประสงค์การเรียนรู้** – เป้าหมายเชิงพฤติกรรม
3.  **เนื้อหาหลัก** – สรุปทฤษฎีและคำอธิบาย
4.  **Infographic** – อินโฟกราฟิกสรุปประเด็นสำคัญ
5.  **Interactive Simulation** – แบบจำลองสถานการณ์โต้ตอบได้
6.  **ตัวอย่างโจทย์** – โจทย์และขั้นตอนการคำนวณอย่างละเอียด
7.  **แบบฝึกหัด** – แบบฝึกหัดทบทวนระหว่างเรียน
8.  **Quiz 10 ข้อ** – แบบทดสอบหลังเรียนประเมินความเข้าใจ
9.  **สรุปบทเรียน** – สรุปสูตรและแนวคิดสำคัญ
10. **ปุ่มกลับหน้าหลัก** – ลิงก์กลับสู่ Physics KruTing Hub (Portal)

---

## <a id="project-structure"></a>📁 โครงสร้างโปรเจกต์ (Project Structure)

```text
physics-kruting-hub/
├── picture/                  # สื่อรูปภาพและไอคอนประจำระบบ
│   ├── EM.png                # ไอคอนบทที่ 15 (แม่เหล็กและไฟฟ้า)
│   ├── thermal.png           # ไอคอนบทที่ 16 (ความร้อนและแก๊ส)
│   ├── solid.png             # ไอคอนบทที่ 17 (ของแข็งและของไหล)
│   ├── app_logo.png          # โลโก้แอปพลิเคชันหลัก
│   ├── icon-192.png          # PWA App Icon (192x192)
│   ├── icon-512.png          # PWA App Icon (512x512)
│   └── apple-touch-icon.png  # iOS Touch Icon (180x180)
├── index.html                # หน้า Web App Portal หลัก (Cyberpunk UI + Firebase Integration)
├── style.css                 # สไตล์ CSS เพิ่มเติมของระบบ
├── manifest.json             # PWA Web App Manifest Specification
├── sw.js                     # Service Worker สคริปต์สำหรับ Cache & Offline Mode
├── markitdown_operater.py    # สคริปต์ Python แปลง PDF เป็น Markdown (Hybrid: MarkItDown + PyMuPDF & Gemini Vision OCR) 🆕
├── .gitignore                # ป้องกันไม่ให้อัปโหลด .env และโฟลเดอร์แคช OCR ขึ้น Git 🆕
├── .env                      # (เฉพาะเครื่องท้องถิ่น) เก็บ GEMINI_API_KEY และ GEMINI_MODEL (ถูก ignore โดย .gitignore)
├── PhysicsBook5.md           # ข้อมูลเนื้อหาหนังสือฟิสิกส์ ม.6 เล่ม 5 (บทที่ 15 - 17)
├── PhysicsBook6.md           # ข้อมูลเนื้อหาคู่มือครูฟิสิกส์ ม.6 เล่ม 6 (บทที่ 18 - 20)
├── PhysicsBook6 Unit 20.md   # ข้อมูลเนื้อหาหนังสือเรียนฟิสิกส์ ม.6 เล่ม 6 บทที่ 20 (109 หน้า) 🆕
├── PROJECT_WORKFLOW.md       # เอกสารแนวทางการทำงานและพัฒนาโปรเจกต์
└── README.md                 # เอกสารอธิบายรายละเอียดโปรเจกต์ (ไฟล์นี้)
```

---

## <a id="installation"></a>⚙️ การติดตั้งและเปิดใช้งาน (Installation & Setup)

1.  **คัดลอกคลังโค้ด (Clone Repository):**
    ```bash
    git clone https://github.com/Nopphorn-Somboonchai/physics-kruting-hub.git
    ```

2.  **เข้าสู่โฟลเดอร์โปรเจกต์:**
    ```bash
    cd physics-kruting-hub
    ```

3.  **รันโปรแกรมบน Local Server:**
    *   **วิธีที่ 1 (VS Code Live Server):** คลิกขวาที่ `index.html` ➔ เลือก **Open with Live Server**
    *   **วิธีที่ 2 (Node.js npx serve):**
        ```bash
        npx serve
        ```
    *   เปิดบราวเซอร์ไปที่ `http://localhost:3000` หรือ URL ที่ปรากฏ

---

## <a id="pdf-to-markdown"></a>📄 เครื่องมือแปลง PDF เป็น Markdown (`markitdown_operater.py`)

สคริปต์ `markitdown_operater.py` ได้รับการอัปเดตเป็นระบบ **Hybrid PDF-to-Markdown** เพื่อรองรับทั้งไฟล์ PDF ที่มีข้อความปกติ (Text PDF) และไฟล์หนังสือสแกนที่เป็นภาพล้วน (Scanned PDF เช่น `PhysicsBook6 Unit 20.pdf` จำนวน 109 หน้า)

### ✨ สิ่งที่อัปเดตใหม่
*   **ตรวจจับโหมดอัตโนมัติ (`--mode auto`):** หาก PDF มี Text Layer จะใช้ `MarkItDown` ตามเดิม แต่หากเป็น Scanned PDF จะสลับไปใช้ `PyMuPDF` ดึงภาพต้นฉบับ (ไม่ upscale) ส่งให้ **Gemini Vision API** ผ่าน OpenAI-compatible endpoint
*   **Prompt เฉพาะตำราฟิสิกส์ สสวท. + Post-cleanup:**
    *   แปลงสมการ, ตัวห้อย/ตัวยก และสัญลักษณ์นิวเคลียร์เป็น LaTeX (เช่น `${}^{235}_{92}\mathrm{U}$`, `$\beta^-$`)
    *   บังคับโครงสร้าง Markdown Table ให้มีจำนวนคอลัมน์เท่ากันทุกแถว (รองรับการยุบหัวตารางผสานเซลล์)
    *   ล้าง `&nbsp;` ต้นบรรทัด, `<br>` ลอยนอกตาราง และแก้คำผิดภาษาไทยที่พบบ่อยอัตโนมัติ (เช่น `กัมมันตรังสี`, `ไอโซโทปกัมมันตรังสี`, `ดิวเทอเรียม`, `ดิวเทอรอน`)
*   **Checkpoint / Resume & Retry:** บันทึกผลทีละหน้าไว้ในโฟลเดอร์ `.{ชื่อไฟล์}_ocr_cache/` สามารถหยุดกลางทาง (`Ctrl+C`) แล้วรันต่อจากหน้าที่ค้างได้ทันที (`--resume` เปิดเป็นค่าเริ่มต้น) พร้อม retry + exponential backoff เมื่อ API ขัดข้องชั่วคราว
*   **ป้องกันเขียนทับไฟล์เดิม:** หากไม่ได้ระบุชื่อไฟล์ปลายทาง ระบบจะตั้งชื่อ `.md` ตามชื่อไฟล์ PDF ต้นฉบับอัตโนมัติ (ไม่เขียนทับ `PhysicsBook6.md`)

### 🔧 วิธีการตั้งค่า (Setting & Setup)

1.  **ติดตั้งแพ็กเกจ Python ที่จำเป็น (Python 3.10+):**
    ```powershell
    pip install markitdown PyMuPDF openai pillow
    ```

2.  **ขอ Gemini API Key และตรวจโควตาบัญชี:**
    *   สร้าง API Key ได้ที่ [Google AI Studio API Keys](https://aistudio.google.com/apikey)
    *   ตรวจสอบชื่อโมเดลและโควตา (RPM / TPM / RPD) ของบัญชีได้ที่ [Google AI Studio Rate Limit](https://aistudio.google.com/rate-limit)

3.  **สร้างไฟล์ `.env` ที่โฟลเดอร์รากของโปรเจกต์** *(ระดับเดียวกับ `markitdown_operater.py`)*:
    ```env
    GEMINI_API_KEY=YOUR_GEMINI_API_KEY
    GEMINI_MODEL=gemini-3.5-flash-lite
    ```
    *   *(ทางเลือก)* หากต้องการตั้งค่าชั่วคราวเฉพาะใน PowerShell สามารถใช้คำสั่ง `$env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"` ได้ แต่โปรดทราบว่าตัวแปรใน PowerShell จะมีลำดับความสำคัญสูงกว่าไฟล์ `.env` (หากต้องการล้างค่าเก่าใน terminal ให้รัน `Remove-Item Env:GEMINI_API_KEY -ErrorAction SilentlyContinue`)
    *   *(ค่าเริ่มต้นของสคริปต์)* โมเดล `gemini-3.5-flash-lite` และหน่วงเวลา `--delay 5` วินาทีต่อหน้า เหมาะกับโควตา Free Tier (`15 RPM` / `500 RPD`)

4.  **ตรวจสอบความปลอดภัยใน `.gitignore`:**
    ตรวจสอบให้แน่ใจว่ามีรายการต่อไปนี้ในไฟล์ `.gitignore` ที่โฟลเดอร์ราก เพื่อไม่ให้ API Key และไฟล์แคชหลุดขึ้น Git:
    ```gitignore
    .env
    .env.*
    .*_ocr_cache/
    __pycache__/
    ```

### ▶️ ตัวอย่างการใช้งาน

```powershell
# 1. ตรวจสอบโครงสร้าง PDF, โหมดที่ตรวจจับได้ และสถานะ API Key (ไม่เรียก API / ไม่เขียนไฟล์)
python markitdown_operater.py --dry-run

# 2. ทดสอบแปลงเฉพาะบางหน้าก่อนรันทั้งเล่ม
python markitdown_operater.py --pages 1,10,26

# 3. แปลงครบทั้งไฟล์ (ค่าเริ่มต้น: PhysicsBook6 Unit 20.pdf -> PhysicsBook6 Unit 20.md)
#    ระบบจะข้ามหน้าที่แคชไว้แล้วโดยอัตโนมัติ
python markitdown_operater.py

# 4. แปลงไฟล์ PDF อื่น (สร้างชื่อไฟล์ .md ตามต้นฉบับอัตโนมัติ)
python markitdown_operater.py "ชื่อไฟล์.pdf"

# 5. บังคับแปลงซ้ำเฉพาะหน้าด้วยโมเดลรุ่นอื่น (เช่น ซ่อมหน้าที่มีสมการ/ตารางซับซ้อน)
python markitdown_operater.py --model gemini-4-hydrogen --delay 13 --no-resume --pages 26
```

### ⚙️ สรุปตัวเลือกคำสั่งหลัก (CLI Options)

| ตัวเลือก | ค่าเริ่มต้น | คำอธิบาย |
| :--- | :--- | :--- |
| `input_file` | `PhysicsBook6 Unit 20.pdf` | ไฟล์ PDF ต้นฉบับ |
| `output_file` | `<input_file>.md` | ไฟล์ Markdown ปลายทาง (ตั้งชื่อตามอินพุตอัตโนมัติ) |
| `--mode` | `auto` | โหมดแปลงไฟล์: `auto`, `ocr` (Gemini Vision), `text` (MarkItDown) |
| `--model` | `gemini-3.5-flash-lite` | รุ่นโมเดล Gemini Vision (อ่านจาก `GEMINI_MODEL` ใน `.env` ได้) |
| `--pages` | *(ทั้งหมด)* | ระบุเลขหน้าเฉพาะที่ต้องการ เช่น `1,10,26` หรือ `1-5,10` |
| `--start-page` / `--end-page` | `1` / หน้าสุดท้าย | กำหนดช่วงหน้าเริ่มต้น–สิ้นสุด (1-indexed) |
| `--resume` / `--no-resume` | `--resume` | เปิด/ปิดการข้ามหน้าที่เคยแคชไว้แล้ว |
| `--delay` | `5.0` | เวลาหน่วงระหว่างแต่ละหน้า (วินาที) เพื่อป้องกันชนลิมิต RPM |
| `--dry-run` | ปิด | ตรวจโครงสร้าง PDF และคอนฟิกโดยไม่เรียก API |

---

## <a id="roadmap"></a>🗺️ แผนการพัฒนาโปรเจกต์ (Project Roadmap)

- [x] **Phase 1: พัฒนาและออกแบบหน้า Portal หลัก (`index.html`)**
  - [x] พัฒนา UI สไตล์ Cyberpunk & Luxury Visual Theme
  - [x] เชื่อมต่อ ฐานข้อมูล Firebase Firestore (Real-time `onSnapshot`)
  - [x] สร้างระบบ Admin Authenticated & Live Link Management (CRUD / Order Swap / Visibility Toggle)
- [x] **Phase 2: ตั้งค่า PWA & Offline Support**
  - [x] จัดทำ `manifest.json` และไอคอนทุกขนาด
  - [x] ลงทะเบียน Service Worker (`sw.js`) รองรับ Offline Caching
- [x] **Phase 3: พัฒนาสื่อบทเรียนโต้ตอบ ม.6 เล่ม 5 (บทที่ 15 - 17) ✅ Completed**
  - [x] บทที่ 15: แม่เหล็กและไฟฟ้า
  - [x] บทที่ 16: ความร้อนและแก๊ส
  - [x] บทที่ 17: ของแข็งและของไหล
- [ ] **Phase 4: พัฒนาสื่อบทเรียนโต้ตอบ ม.6 เล่ม 6 (บทที่ 18 - 20) 🆕 Added**
  - [ ] บทที่ 18: คลื่นแม่เหล็กไฟฟ้า
  - [ ] บทที่ 19: ฟิสิกส์อะตอม
  - [ ] บทที่ 20: ฟิสิกส์นิวเคลียร์และฟิสิกส์อนุภาค
- [ ] **Phase 5: เผยแพร่ระบบสมบูรณ์ขึ้น Hosting (Vercel)**

---

## <a id="final-goal"></a>🎯 เป้าหมายหลัก (Final Goal)

ยกระดับการเรียนการสอนวิชาฟิสิกส์ ระดับชั้น ม.6 (เล่ม 5 และ เล่ม 6) สู่รูปแบบ **Interactive Digital Learning Hub**:
*   ศูนย์รวมเว็บแอปการเรียนรู้ครอบคลุมทั้ง 6 บทเรียนหลัก (บทที่ 15 ถึง บทที่ 20)
*   ระบบจัดการข้อมูลที่ยืดหยุ่น ปลอดภัย และอัปเดตข้อมูลได้แบบ Real-time ผ่าน Firebase
*   รองรับการใช้งานบนอุปกรณ์ทุกประเภททั้งสมาร์ทโฟน แท็บเล็ต และคอมพิวเตอร์แบบ PWA

---

## <a id="author"></a>✍️ ผู้พัฒนา (Author Info)

*   **ครูนพพร สมบูรณ์ชัย (Mr. Nopphorn Somboonchai)**
*   *โครงการพัฒนาสื่อดิจิทัลและแอปพลิเคชันเพื่อการเรียนรู้ ฟิสิกส์ ม.6 (เล่ม 5 และ เล่ม 6)*
*   **GitHub Repository:** [Nopphorn-Somboonchai/physics-kruting-hub](https://github.com/Nopphorn-Somboonchai/physics-kruting-hub)
