from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time



driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://www.youtube.com")

search_bar = driver.find_element(By.NAME, "search_query")
search_bar.send_keys("python tutorial")
search_bar.submit()

first_list = driver.find_element(By.XPATH, '//*[@id="video-title"]')
first_list.click()

time.sleep(20)
driver.close()

