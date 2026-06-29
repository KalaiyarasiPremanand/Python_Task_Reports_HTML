import time

from selenium import webdriver
def test_Myfirst_program():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.youtube.com")
    time.sleep(5)
    driver.get("https://www.bing.com")
    time.sleep(5)