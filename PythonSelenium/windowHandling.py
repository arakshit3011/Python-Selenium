
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "Click Here").click()

windowsOpened=driver.window_handles
driver.switch_to.window(windowsOpened[1]) #switching to the new window opened
print(driver.find_element(By.TAG_NAME, "h3").text)


driver.switch_to.window(windowsOpened[0]) #switching back to the original window
assert driver.find_element(By.TAG_NAME, "h3").text == "Opening a new window"
driver.close() # closing the current window