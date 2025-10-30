from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/dropdown")

dropdown = Select(driver.find_element(By.ID, "dropdown"))
dropdown.select_by_visible_text("Option 2")
print("Selected:", dropdown.first_selected_option.text)

# Take screenshot
driver.save_screenshot("dropdown_selection.png")
print("Screenshot saved as dropdown_selection.png")

# Keep browser open for 10 seconds
time.sleep(10)

driver.quit()
