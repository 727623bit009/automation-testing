from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/login")

driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

# Correct locator for the login button
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

message = driver.find_element(By.ID, "flash").text
print("Message:", message)
time.sleep(20)
driver.quit()
