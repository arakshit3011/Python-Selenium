
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

driver = webdriver.Chrome()
driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()

driver.switch_to.frame("mce_0_ifr") #switching to the frame using id
driver.find_element(By.ID, "tinymce").clear() #clearing the text 
driver.find_element(By.ID, "tinymce").send_keys("Hello World") #sending the text to the text box inside the frame

driver.switch_to.default_content() #switching back to the default content from the frame
print(driver.find_element(By.TAG_NAME, "h3").text) #printing the text outside the frame
