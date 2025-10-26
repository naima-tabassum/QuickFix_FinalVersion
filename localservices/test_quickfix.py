from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Path to your ChromeDriver
service = Service(r"C:\Users\Asus\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")

# Create browser instance
driver = webdriver.Chrome(service=service)

# Step 1: Open your QuickFix homepage (change URL if needed)
driver.get("http://127.0.0.1:8000/")  # If your site runs locally
driver.maximize_window()

# Wait for a few seconds to load
time.sleep(3)

# Step 2: Try to find “Login” or “Register” button (if exists)
try:
    login_link = driver.find_element(By.LINK_TEXT, "Login")
    print("✅ Login link found! Website loaded successfully.")
except:
    print("⚠️ Login link not found. But website opened.")

# Step 3: Keep browser open for 5 seconds
time.sleep(5)

# Step 4: Close the browser
driver.quit()
