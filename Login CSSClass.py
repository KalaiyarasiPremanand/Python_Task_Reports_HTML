import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(4)

driver.find_element(By.CSS_SELECTOR,"#username").send_keys("student")
time.sleep(4)

driver.find_element(By.CSS_SELECTOR,"input[name='password']").send_keys("Password123")
time.sleep(4)

driver.find_element(By.CSS_SELECTOR,".btn").click()
time.sleep(4)