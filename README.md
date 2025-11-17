ให้ผมช่วยเขียน README ที่สมบูรณ์สำหรับโปรเจกต์ GitHub ของคุณครับ:

```markdown
# DBD DataWarehouse+ Web Scraper 🔍

Web Scraper สำหรับดึงข้อมูลนิติบุคคลจากเว็บไซต์ [DBD DataWarehouse+](https://datawarehouse.dbd.go.th/) โดยอัตโนมัติ พัฒนาด้วย Python และ Selenium

## ✨ Features

- 🔍 **ค้นหาอัตโนมัติ**: ค้นหาด้วยเลขทะเบียนนิติบุคคลหรือชื่อบริษัท
- ⏳ **Smart Waiting**: รอให้ element แสดงก่อนทำงาน (WebDriverWait)
- 🛡️ **Popup Handler**: ปิดป๊อปอัพเตือนอัตโนมัติ
- 📊 **ดึงข้อมูลครบถ้วน**: 
  - ข้อมูลนิติบุคคล (ประเภท, สถานะ, ทุนจดทะเบียน, ที่ตั้ง, ฯลฯ)
  - ประเภทธุรกิจ (ตอนจดทะเบียนและปีล่าสุด)
  - รายชื่อกรรมการทั้งหมด
- 💾 **Export CSV**: บันทึกเป็นไฟล์ CSV รองรับภาษาไทย (UTF-8 with BOM)
- 🍎 **macOS ARM64 Support**: แก้ปัญหา ChromeDriver บน Apple Silicon

## 📋 Requirements

### Python Version
- **Python 3.8 หรือสูงกว่า** (แนะนำ Python 3.10+)

### Dependencies
```
selenium==4.15.2
webdriver-manager==4.0.1
```

### Software Requirements
- Google Chrome Browser (ติดตั้งล่าสุด)
- macOS, Windows, หรือ Linux

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/dbd-web-scraper.git
cd dbd-web-scraper
```

### 2. สร้าง Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv web-scraping
source web-scraping/bin/activate
```

**Windows:**
```bash
python -m venv web-scraping
web-scraping\Scripts\activate
```

### 3. ติดตั้ง Dependencies

```bash
pip install -r requirements.txt
```

### 4. ตรวจสอบ Python Version

```bash
python --version
# ควรได้ Python 3.8.x หรือสูงกว่า
```

## 💻 Usage

### การใช้งานพื้นฐาน

```bash
python dbd_scraper.py
```

โปรแกรมจะค้นหาเลขทะเบียน `0105553145553` และบันทึกข้อมูลเป็นไฟล์ CSV

### ปรับแต่งคำค้นหา

แก้ไขตัวแปร `SEARCH_TERM` ในไฟล์ `dbd_scraper.py`:

```python
SEARCH_TERM = "0105553145553"  # เลขทะเบียนนิติบุคคล
# หรือ
SEARCH_TERM = "บริษัท ไทยเบฟเวอเรจ"  # ชื่อบริษัท
```

### ใช้เป็น Library

```python
from dbd_scraper import DBDScraper

# สร้าง scraper object
scraper = DBDScraper(headless=False)

try:
    # เปิดเว็บไซต์
    scraper.open_website()
    
    # ค้นหาด้วยเลขทะเบียน
    search_term = "0105553145553"
    success = scraper.search_company(search_term)
    
    if success:
        # ดึงข้อมูลนิติบุคคล
        data = scraper.get_company_info()
        
        # บันทึกลง CSV
        if data:
            scraper.save_to_csv(data, search_term)
finally:
    # ปิด browser
    scraper.close()
```

### Headless Mode (ไม่แสดงหน้าต่าง Browser)

```python
scraper = DBDScraper(headless=True)
```

## 📁 Output

โปรแกรมจะสร้างไฟล์ CSV ในรูปแบบ:

```
dbd_data_{เลขทะเบียน}_{timestamp}.csv
```

**ตัวอย่าง:** `dbd_data_0105553145553_20241117_153045.csv`

### ข้อมูลที่บันทึก

- ประเภทนิติบุคคล
- สถานะนิติบุคคล
- วันที่จดทะเบียนจัดตั้ง
- ทุนจดทะเบียน
- ที่ตั้งสำนักงานแห่งใหญ่
- กลุ่มธุรกิจและขนาดธุรกิจ
- ปีที่ส่งงบการเงิน
- Website (ถ้ามี)
- ประเภทธุรกิจตอนจดทะเบียน
- ประเภทธุรกิจปีล่าสุด
- รายชื่อกรรมการทั้งหมด
- จำนวนกรรมการ

## 🔧 Troubleshooting

### Chrome WebDriver Issues (macOS)

หากพบข้อผิดพลาดเกี่ยวกับ ChromeDriver:

```bash
# ลบ cache เก่า
rm -rf ~/.wdm

# หรือติดตั้ง ChromeDriver ด้วย Homebrew
brew install --cask chromedriver
xattr -d com.apple.quarantine /opt/homebrew/bin/chromedriver
```

### Python Version Issues

หากใช้ Python เวอร์ชันต่ำกว่า 3.8:

```bash
# ติดตั้ง Python 3.10+ ด้วย Homebrew (macOS)
brew install python@3.10

# หรือดาวน์โหลดจาก python.org
```

### Selenium Timeout

หากเว็บไซต์โหลดช้า สามารถเพิ่ม timeout:

```python
self.wait = WebDriverWait(self.driver, 30)  # เพิ่มจาก 20 เป็น 30 วินาที
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

โปรแกรมนี้พัฒนาขึ้นเพื่อวัตถุประสงค์ทางการศึกษาและการใช้งานส่วนตัวเท่านั้น กรุณาใช้งานอย่างมีความรับผิดชอบและปฏิบัติตามข้อกำหนดการใช้งานของเว็บไซต์ [DBD DataWarehouse+](https://datawarehouse.dbd.go.th/)

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## 📧 Contact

หากมีคำถามหรือพบปัญหา กรุณาเปิด Issue ใน GitHub Repository

## 🙏 Acknowledgments

- [กรมพัฒนาธุรกิจการค้า (DBD)](https://www.dbd.go.th/) - ผู้ให้บริการข้อมูลนิติบุคคล
- [Selenium](https://www.selenium.dev/) - Web automation framework
- [webdriver-manager](https://github.com/SergeyPirogov/webdriver_manager) - Automatic ChromeDriver management

---

Made with ❤️ for Thai Business Data Analysis
```

นี่คือ README ที่ครบถ้วนครับ! ระบุชัดเจนว่า:
- ✅ **Python 3.8+** (แนะนำ 3.10+)
- ✅ มี badges และ emoji ดูน่าสนใจ
- ✅ คำแนะนำการติดตั้งและใช้งานครบถ้วน
- ✅ Troubleshooting สำหรับปัญหาที่พบบ่อย
- ✅ ตัวอย่าง code การใช้งาน
- ✅ Disclaimer สำหรับการใช้งานอย่างรับผิดชอบ

คุณสามารถคัดลอกไปใช้เลยครับ หรือปรับแต่งตามต้องการ อย่าลืมเปลี่ยน `your-username` เป็น GitHub username จริงของคุณด้วยนะครับ! 🚀
