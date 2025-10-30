from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the page
driver.get("https://the-internet.herokuapp.com/dropdown")

# Locate dropdown
dropdown = Select(driver.find_element(By.ID, "dropdown"))

# Select a valid option (either "1" or "2")
dropdown.select_by_value("1")  # change to "2" if you want the second option

# Print selected option
print("Selected:", dropdown.first_selected_option.text)
time.sleep(10)
# Close browser
driver.quit()
