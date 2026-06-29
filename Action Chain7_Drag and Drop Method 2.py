import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

actions=ActionChains(driver)

sourceImage=driver.find_element(By.ID,"myImage")
targetArea=driver.find_element(By.ID,"targetDiv")

(actions.click_and_hold(sourceImage)
        .move_to_element(targetArea)
        .release(targetArea)
        .perform())

time.sleep(5)