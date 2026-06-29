import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

simplealertbox=driver.find_element(By.XPATH,"//button[text()='Generate Alert Box']")
simplealertbox.click()

time.sleep(3)
# switch to alert
alert=driver.switch_to.alert
alert.accept()  # which clicks OK

time.sleep(5)