from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

words = ["кот"]

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.bukvarix.com")

time.sleep(2)

for word in words:
    print(f"\nПоиск слова: {word}")

    driver.find_element(By.ID, "SearchFormIndexQ").send_keys(word)
    time.sleep(1)

    search_button = driver.find_element(By.XPATH, "//input[@type='submit' and @value='Найти']") #нажатие кнопки "найти"
    search_button.click()

    time.sleep(3)

    download_button = driver.find_element(By.CSS_SELECTOR, "a.report-download-button") #нажатие кнопки для загрузки csv
    download_button.click()

    print(f"Файл CSV для '{word}' скачан.")

    time.sleep(2)

driver.quit()
