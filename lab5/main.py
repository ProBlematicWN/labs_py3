from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

username = "test123"
password = "test123"

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://quotes.toscrape.com/login")

time.sleep(2)

driver.find_element(By.ID, "username").send_keys(username)
driver.find_element(By.ID, "password").send_keys(password)

driver.find_element(By.CSS_SELECTOR, 'input[type="submit"]').click()

time.sleep(2)

message = driver.find_element(By.CLASS_NAME, "container").text
print(message)

driver.quit()
