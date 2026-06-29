import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.youtube.com")
time.sleep(5)
driver.get("https://www.bing.com")
time.sleep(5)
driver.back()
time.sleep(5)
driver.forward()
time.sleep(5)
driver.refresh()
time.sleep(5)
driver.quit()




import time
from selenium import webdriver

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.google.com")
time.sleep(5)
driver.get("https://www.bing.com/")
time.sleep(5)
driver.back()  #used to navigate back page
time.sleep(5)
driver.forward() #used to navigate forward page
time.sleep(5)
driver.refresh()  #used to Refresh the page
time.sleep(5)

