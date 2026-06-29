import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

actions=ActionChains(driver)
menu=driver.find_element(By.XPATH,"//ul[@id='menu-artoftestingmenu']/li[2]/a")

#Move to Element-> Mouse Hovering
actions.move_to_element(menu).perform()

time.sleep(5)