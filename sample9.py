from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the page
driver.get("https://the-internet.herokuapp.com/checkboxes")

# Find all checkboxes
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

# Click each checkbox and print its state
for cb in checkboxes:
    cb.click()
    print("Checked:", cb.is_selected())
time.sleep(10)
# Close browser
driver.quit()
