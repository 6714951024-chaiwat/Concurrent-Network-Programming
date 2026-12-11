# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)

**รายวิชา:** [Network Programming](https://cpe.rbru.ac.th/apps/ecourse/c/6aec3c1e52f1059c63a107ac/materials)

**เสนอ:** อาจารย์ ศิวกุล คุณสุข

**จัดทำโดย:** นาย ไชยวัฒน์ แก้วเกตุ รหัสนักศึกษา 6714951024

---

## 📌 สรุปแบบฝึกหัด
Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบไปด้วย 2 ส่วนหลักคือ:
1. **Multithreading** - การดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** - การใช้ `asyncio` และ `aiohttp` เพื่อดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)

---

## 📁 โครงสร้างโปรเจกต์
- [📂 Multithreading](./Multithreading) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 1
- [📂 Asynchronous](./Asynchronous) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 2

---

## ⚙️ วิธีการทดสอบและรันโปรแกรม

### 1. การติดตั้งไลบรารีที่จำเป็น
```bash
# ติดตั้งสำหรับการทดสอบ Multithreading
pip install requests

# ติดตั้งสำหรับการทดสอบ Asynchronous
pip install aiohttp
```

### 2. การรันแบบฝึกหัดที่ 1 (Multithreading)
```bash
python Multithreading/Multithreading.py
```

### 3. การรันแบบฝึกหัดที่ 2 (Asynchronous)
```bash
python Asynchronous/Asynchronous.py
```

---

## 📸 ผลการทำงานและคำอธิบาย

📸 ผลการทำงานและคำอธิบาย
🔴 แบบฝึกหัดที่ 1: Multithreading

เป็นการใช้ไลบรารี threading ในการเริ่มดาวน์โหลดหน้าเว็บต่างๆ พร้อมกันในเวลาเดียว โดยไม่ต้องรอให้อันแรกเสร็จก่อน

ภาพผลลัพธ์การรัน:

ผลลัพธ์ Multithreading
<img width="533" height="169" alt="Screenshot 2026-12-11 141223" src="https://github.com/user-attachments/assets/85396821-e2b3-490e-a4cb-7f620c065137" />


คำอธิบายภาพ: จากภาพจะเห็นว่าข้อความ Starting download ของทุก URL เกิดขึ้นเกือบพร้อมกัน แสดงว่า Threads ทำงานพร้อมกัน ส่วนลำดับของ Finished download ไม่เรียงตามตอนเริ่ม เพราะแต่ละ Thread เสร็จไม่พร้อมกัน และบรรทัดสุดท้าย All downloads completed. แสดงหลังจาก join() รอครบทุก Thread แล้ว (Status Code 403 และ 429 มาจากฝั่งเซิร์ฟเวอร์ที่จำกัดคำขอ ไม่ใช่ข้อผิดพลาดของโปรแกรม)

🔵 แบบฝึกหัดที่ 2: Asynchronous Programming (Asyncio)

เป็นการพัฒนาแบบไม่บล็อกการทำงานด้วยไลบรารี asyncio และ aiohttp ซึ่งทำงานใน Thread เดียวแต่สลับงานระหว่างรอการตอบกลับจากเครือข่าย

ภาพผลลัพธ์การรัน:

ผลลัพธ์ Asynchronous
<img width="464" height="144" alt="Screenshot 2026-12-11 141142" src="https://github.com/user-attachments/assets/6cfe8e19-ab50-48d1-bb9a-10a702f79f9d" />


คำอธิบายภาพ: โปรแกรมเริ่มดาวน์โหลดทุก URL ก่อน แล้วสลับไปทำงานอื่นระหว่างรอการตอบกลับ (await) โดย Event Loop ตัวเดียวจัดการทั้งหมด จึงใช้ทรัพยากรน้อยกว่าการสร้างหลาย Threads
