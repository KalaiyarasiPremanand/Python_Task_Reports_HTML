from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://artoftesting.com/samplesiteforselenium")
driver.maximize_window()
check_box = driver.find_element(By.XPATH,"//input[@value='Performance']")
if check_box.is_enabled() and check_box.is_displayed() and not check_box.is_selected():
    check_box.click()
    print("check box clicked")
else:
    print("check box not clickable")