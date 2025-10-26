from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# ✅ Step 1: ChromeDriver path
service = Service(r"C:\Users\Asus\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")

# ✅ Step 2: Create Chrome browser instance
driver = webdriver.Chrome(service=service)
driver.set_window_size(1120, 800)

# ✅ Step 3: Open Login Page
driver.get("http://127.0.0.1:8000/")
print("Opened Login Page ✅")
time.sleep(2)

# ✅ Step 4: Fill username and password
driver.find_element(By.NAME, "username").send_keys("testuser")
driver.find_element(By.NAME, "password").send_keys("Quickfix@1234")

# ✅ Step 5: Click the Login button
driver.find_element(By.XPATH, "//button[text()='Login']").click()
print("Logged In Successfully ✅")
time.sleep(3)

# ✅ Step 6: Open Home Page
driver.get("http://127.0.0.1:8000/home/")
print("Opened Home Page ✅")
time.sleep(3)

# ✅ Step 7: Open About Us Page
driver.get("http://127.0.0.1:8000/about/")
print("Opened About Us Page ✅")
time.sleep(3)

# ✅ Step 8: Open Contact Page
driver.get("http://127.0.0.1:8000/contact/")
print("Opened Contact Page ✅")
time.sleep(3)

# ✅ Step 9: Close the browser
print("All Pages (Login → Home → About → Contact) Opened Successfully 🎉")
driver.close()
