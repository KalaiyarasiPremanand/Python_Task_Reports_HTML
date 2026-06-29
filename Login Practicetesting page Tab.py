import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(4)

#store parent window
parent_window=driver.current_window_handle

#to open new window
driver.switch_to.new_window('window')
#child_window =driver.current_window_handle
time.sleep(4)

driver.get("https://www.amazon.in")
print("Child Window Title ",driver.title)
time.sleep(4)

driver.switch_to.window(parent_window)
print(driver.title)
time.sleep(4)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")

dropdown=driver.find_element(By.ID,"dropdown-class-example")
select=Select(dropdown)
#select.select_by_index(3)
#select.select_by_value("option1")
select.select_by_visible_text("Option2")

time.sleep(6)