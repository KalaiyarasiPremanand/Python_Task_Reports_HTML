****************************
import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

confirmationalert=driver.find_element(By.XPATH,"//button[text()='Generate Confirm Box']")
confirmationalert.click()

time.sleep(3)
# switch to alert
alert=driver.switch_to.alert

print(alert.text) # get the alert prompt
#alert.accept()  # which clicks OK
alert.dismiss() #which clicks cancel
time.sleep(5)