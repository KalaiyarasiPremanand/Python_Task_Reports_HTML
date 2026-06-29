import time

from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window() 
driver.get("https://www.youtube.com")
print("browser opened")
#driver = webdriver.edge
print(driver.title)
print(driver.current_url)
time.sleep(10)
driver.quit()
print("browser closed")



import time

from selenium import webdriver

driver=webdriver.Chrome()
#driver=webdriver.Edge()  # open the edge browser
print("Browser opened")
driver.maximize_window()  #to maximize the browser
driver.get("https://www.youtube.com/")  #open the website
print(driver.title)  # this is used to fetch the title of the page
print(driver.current_url)  # used to fetch the current page URL
time.sleep(15)
driver.quit()   #Closing the browser
print("Browser closed")


