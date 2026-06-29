import time

from selenium import webdriver

#driver=webdriver.Firefox()

options=webdriver.FirefoxOptions()
#options.add_argument('--headless') # Performing headleass mode automation
#options.add_argument("-private") #private window(incognito)
options.accept_insecure_certs=True #ignoring the warning(SSL) and opening the website

options.add_argument('--width=1920')
options.add_argument('--height=1080')

options.set_preference("dom.webnotifications.enabled", False)
options.set_preference("browser.download.folderList", 1)

driver=webdriver.Firefox(options=options)
driver.get("http://google.com")
print(driver.title)
time.sleep(5)