from selenium import webdriver
import time

#from selenium.webdriver.chrome.service import Service
#service_obj = Service('C:/Users/240100022025/OneDrive - CGM/Desktop/PythonSelenium/chromedriver.exe') --> to get the path of the chromedriver.exe file


driver = webdriver.Edge()
#time.sleep(5)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
