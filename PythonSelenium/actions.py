
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomaionPractice/#/")
driver.window().maximize_window()

action = ActionChains(driver)

action.move_to_element(driver.find_element(By.ID, "mousehover")).perform() #to move to the element, perform() is used to perform the action
action.context_click(driver.find_element(By.LINK_TEXT, "Top")).perform() #to right click on the element, perform() is used to perform the action