import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/contact/")

time.sleep(3)

actions=ActionChains(driver)

firstname=driver.find_element(By.ID,"wpforms-161-field_0")
lastname=driver.find_element(By.ID,"wpforms-161-field_0-last")

#Type the name
firstname.send_keys("Premanand")

#Select all and Copy

actions.click(firstname).key_down(Keys.CONTROL).send_keys("a").send_keys("c").key_up(Keys.CONTROL).perform()

#pasting

actions.click(lastname).key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()

time.sleep(5)