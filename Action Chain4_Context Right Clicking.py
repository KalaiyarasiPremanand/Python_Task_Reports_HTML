import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

actions=ActionChains(driver)
button=driver.find_element(By.ID,"idOfButton")
#Right click
actions.context_click(button).perform()

time.sleep(5)