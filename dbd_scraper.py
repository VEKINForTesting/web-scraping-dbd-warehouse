"""
Web Scraper สำหรับเว็บไซต์ DBD DataWarehouse+
https://datawarehouse.dbd.go.th/
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import csv
from datetime import datetime


class DBDScraper:
    def __init__(self, headless=False):
        """
        Initialize DBD Scraper
        
        Args:
            headless (bool): รัน browser แบบไม่แสดงหน้าต่าง (default: False)
        """
        chrome_options = Options()
        if headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # แก้ปัญหา ChromeDriver สำหรับ macOS ARM64
        try:
            driver_path = ChromeDriverManager().install()
            
            # ตรวจสอบว่า path ที่ได้มาถูกต้องหรือไม่
            if not os.path.isfile(driver_path):
                # ถ้าเป็นไดเรกทอรี ให้หาไฟล์ chromedriver ข้างใน
                if os.path.isdir(driver_path):
                    # หาไฟล์ chromedriver ในโฟลเดอร์
                    for file in os.listdir(driver_path):
                        if file == 'chromedriver':
                            driver_path = os.path.join(driver_path, file)
                            break
            
            # ตรวจสอบว่าไฟล์มีสิทธิ์ execute หรือไม่
            if os.path.isfile(driver_path):
                os.chmod(driver_path, 0o755)
            
            self.driver = webdriver.Chrome(
                service=Service(driver_path),
                options=chrome_options
            )
        except Exception as e:
            print(f"⚠️  เกิดปัญหากับ webdriver-manager: {str(e)}")
            print("🔄 กำลังลองใช้ ChromeDriver จากระบบ...")
            # ลองใช้ chromedriver จากระบบโดยตรง
            self.driver = webdriver.Chrome(options=chrome_options)
        
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
    
    def open_website(self):
        """เปิดเว็บไซต์ DBD DataWarehouse+"""
        print("🌐 กำลังเปิดเว็บไซต์...")
        self.driver.get("https://datawarehouse.dbd.go.th/")
        time.sleep(2)  # รอให้หน้าเว็บโหลด
        
        # ตรวจสอบว่ามีป๊อปอัพเตือนหรือไม่ และปิดมัน
        try:
            close_popup_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'ปิด')]"))
            )
            print("⚠️  พบป๊อปอัพเตือน กำลังปิด...")
            close_popup_button.click()
            time.sleep(1)
        except:
            print("ℹ️  ไม่พบป๊อปอัพเตือน")
    
    def search_company(self, search_term):
        """
        ค้นหาข้อมูลนิติบุคคล
        
        Args:
            search_term (str): คำค้นหา (ชื่อบริษัท, เลขทะเบียน, ฯลฯ)
        """
        print(f"🔍 กำลังค้นหา: '{search_term}'")
        
        # รอให้ช่องค้นหาแสดงและพร้อมใช้งาน
        try:
            # ใช้ selector ที่ตรงกับ input ของเว็บไซต์
            search_input = self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "input.form-control[placeholder*='ค้นหาด้วยชื่อหรือเลขทะเบียนนิติบุคคล']"))
            )
            print("✅ พบช่องค้นหาแล้ว")
            
            # กรอกคำค้นหา
            search_input.clear()
            search_input.send_keys(search_term)
            time.sleep(1)
            
            # รอให้ปุ่มค้นหาแสดงและสามารถคลิกได้ (ใช้ id="searchicon")
            search_button = self.wait.until(
                EC.element_to_be_clickable((By.ID, "searchicon"))
            )
            print("✅ พบปุ่มค้นหาแล้ว")
            
            # คลิกปุ่มค้นหา
            search_button.click()
            print("✅ คลิกปุ่มค้นหาเรียบร้อย")
            
            # รอให้ card-infos แสดง
            print("⏳ กำลังรอข้อมูลนิติบุคคล...")
            card_infos = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'card-infos')]"))
            )
            print("✅ พบข้อมูลนิติบุคคลแล้ว")
            time.sleep(2)  # รอให้ข้อมูลโหลดครบ
            return True
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {str(e)}")
            return False
    
    def get_company_info(self):
        """ดึงข้อมูลนิติบุคคลจาก card-infos"""
        # ตรวจสอบว่า H5 'ข้อมูลนิติบุคคล' ปรากฏหรือไม่
        try:
            print("กำลังรอให้ H5 'ข้อมูลนิติบุคคล' ปรากฏ...")
            card_title_locator = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, "//h5[contains(@class, 'card-title') and normalize-space() = 'ข้อมูลนิติบุคคล']"))
            )
            print("เจอ Element และมองเห็นได้แล้ว!")
        
        except Exception as e:
            print(f"เกิดข้อผิดพลาด: {e}")
            
        try:
            print("📊 กำลังดึงข้อมูลนิติบุคคล...")
            
            # ข้อมูลนิติบุคคล (card แรก)
            company_info = {}
            try:
                card1 = self.driver.find_element(By.XPATH, "//h5[text()='ข้อมูลนิติบุคคล']/parent::div")
                rows = card1.find_elements(By.CSS_SELECTOR, ".row.g-2 > div")
                
                for i in range(0, len(rows), 2):
                    if i + 1 < len(rows):
                        key = rows[i].text.strip()
                        value = rows[i + 1].text.strip()
                        company_info[key] = value
                
                print("✅ ดึงข้อมูลนิติบุคคลสำเร็จ")
            except Exception as e:
                print(f"⚠️  ไม่สามารถดึงข้อมูลนิติบุคคล: {str(e)}")
            
            # ประเภทธุรกิจ (card ที่สอง)
            business_type_info = {}
            try:
                card2 = self.driver.find_element(By.XPATH, "//h5[text()='ประเภทธุรกิจตอนจดทะเบียน']/parent::div")
                rows = card2.find_elements(By.CSS_SELECTOR, ".row.g-2 > div")
                
                # ประเภทธุรกิจตอนจดทะเบียน
                for i in range(0, len(rows), 2):
                    if i + 1 < len(rows):
                        key = rows[i].text.strip()
                        value = rows[i + 1].text.strip()
                        business_type_info[f"จดทะเบียน_{key}"] = value
                
                # ประเภทธุรกิจที่ส่งงบการเงินปีล่าสุด
                try:
                    card2_latest = self.driver.find_element(By.XPATH, "//h5[text()='ประเภทธุรกิจที่ส่งงบการเงินปีล่าสุด']/parent::div")
                    rows_latest = card2_latest.find_elements(By.CSS_SELECTOR, ".row.g-2 > div")
                    
                    for i in range(0, len(rows_latest), 2):
                        if i + 1 < len(rows_latest):
                            key = rows_latest[i].text.strip()
                            value = rows_latest[i + 1].text.strip()
                            business_type_info[f"ปีล่าสุด_{key}"] = value
                except:
                    pass
                
                print("✅ ดึงข้อมูลประเภทธุรกิจสำเร็จ")
            except Exception as e:
                print(f"⚠️  ไม่สามารถดึงข้อมูลประเภทธุรกิจ: {str(e)}")
            
            # รายชื่อกรรมการ (card ที่สาม)
            directors_info = {}
            try:
                card3 = self.driver.find_element(By.XPATH, "//h5[text()='รายชื่อกรรมการ']/parent::div")
                directors_list = card3.find_elements(By.CSS_SELECTOR, "ol li")
                
                directors = []
                for director in directors_list:
                    directors.append(director.text.strip())
                
                directors_info['รายชื่อกรรมการ'] = ' | '.join(directors)
                directors_info['จำนวนกรรมการ'] = str(len(directors))
                
                print(f"✅ ดึงข้อมูลกรรมการสำเร็จ ({len(directors)} คน)")
            except Exception as e:
                print(f"⚠️  ไม่สามารถดึงข้อมูลกรรมการ: {str(e)}")
            
            return {
                'company_info': company_info,
                'business_type_info': business_type_info,
                'directors_info': directors_info
            }
            
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาดในการดึงข้อมูล: {str(e)}")
            return None
    
    def save_to_csv(self, data, search_term):
        """บันทึกข้อมูลลงไฟล์ CSV"""
        if not data:
            print("⚠️  ไม่มีข้อมูลให้บันทึก")
            return
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"dbd_data_{search_term}_{timestamp}.csv"
            
            print(f"💾 กำลังบันทึกข้อมูลลงไฟล์: {filename}")
            
            # รวมข้อมูลทั้งหมด
            all_data = {}
            all_data.update(data['company_info'])
            all_data.update(data['business_type_info'])
            all_data.update(data['directors_info'])
            
            # เพิ่มเลขทะเบียนที่ค้นหา
            all_data['เลขทะเบียนที่ค้นหา'] = search_term
            all_data['วันที่ดึงข้อมูล'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # บันทึกเป็น CSV
            with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['หัวข้อ', 'ข้อมูล'])
                
                for key, value in all_data.items():
                    writer.writerow([key, value])
            
            print(f"✅ บันทึกข้อมูลสำเร็จ: {filename}")
            
            # แสดงข้อมูลสรุป
            print("\n" + "="*70)
            print("📋 สรุปข้อมูลที่บันทึก")
            print("="*70)
            
            if data['company_info']:
                print("\n【ข้อมูลนิติบุคคล】")
                for key, value in data['company_info'].items():
                    print(f"  • {key}: {value}")
            
            if data['business_type_info']:
                print("\n【ประเภทธุรกิจ】")
                for key, value in data['business_type_info'].items():
                    print(f"  • {key}: {value}")
            
            if data['directors_info']:
                print("\n【กรรมการ】")
                for key, value in data['directors_info'].items():
                    print(f"  • {key}: {value}")
            
            print("\n" + "="*70)
            
        except Exception as e:
            print(f"❌ ไม่สามารถบันทึกไฟล์ได้: {str(e)}")
    
    def close(self):
        """ปิด browser"""
        print("🔒 ปิด browser")
        self.driver.quit()


def main():
    """ฟังก์ชันหลักสำหรับรันโปรแกรม"""
    
    # ตัวแปรสำหรับคำค้นหา - สามารถเปลี่ยนได้ตามต้องการ
    SEARCH_TERM = "0105553145553"
    
    # สร้าง scraper object
    scraper = DBDScraper(headless=False)
    
    try:
        # เปิดเว็บไซต์
        scraper.open_website()
        
        # ค้นหาด้วย search term ที่กำหนด
        success = scraper.search_company(SEARCH_TERM)
        
        if success:
            # ดึงข้อมูลนิติบุคคล
            data = scraper.get_company_info()
            
            if data:
                # บันทึกข้อมูลลง CSV
                scraper.save_to_csv(data, SEARCH_TERM)
        
        # รอสักครู่เพื่อให้เห็นผล
        print("\n⏳ รอ 3 วินาทีก่อนปิด browser...")
        time.sleep(3)
        
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {str(e)}")
    
    finally:
        # ปิด browser
        scraper.close()


if __name__ == "__main__":
    main()

