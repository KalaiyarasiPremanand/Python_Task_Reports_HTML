import time

from selenium import webdriver

driver=webdriver.Chrome()

driver.maximize_window()
driver.get("https://www.amazon.in")

time.sleep(5)

# get the page title using Java Script
title=driver.execute_script("return document.title")
print(title)

#get the Current URL using JavaScript

url=driver.execute_script("return document.URL")
print(url)

#Scroll Down

driver.execute_script("window.scrollBy(0,1500)")

time.sleep(10)

#Scroll Up(Mes: Pixel)

driver.execute_script("window.scrollBy(0,-1500)")