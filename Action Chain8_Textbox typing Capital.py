import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://artoftesting.com/samplesiteforselenium")

time.sleep(3)

actions=ActionChains(driver)

textbox=driver.find_element(By.ID,"fname")

actions.click(textbox).key_down(Keys.SHIFT).send_keys("kalaiyarasi").key_up(Keys.SHIFT).perform()
#key.down means pressing and
#send_keys means type text and
# key_up means release shift key holding.
time.sleep(6)