from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open Google
driver.get("https://www.google.com")

# Ensure the directory exists
os.makedirs("screenshots", exist_ok=True)

# Save screenshot with proper file name and extension
screenshot_path = "screenshots/google.png"
driver.save_screenshot(screenshot_path)

print(f"Screenshot saved at {screenshot_path}")

# Close browser
driver.quit()
