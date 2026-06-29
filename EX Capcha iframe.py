import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/contact/")
time.sleep(4)

frame1=driver.find_element(By.XPATH,"//iframe[@title='reCAPTCHA']")
driver.switch_to.frame(frame1)

driver.find_element(By.XPATH,"//div[@class='recaptcha-checkbox-border']").click()

time.sleep(10)

driver.switch_to.default_content()