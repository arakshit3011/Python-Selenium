
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

chrome_options= webdriver.ChromeOptions()
chrome_options.add_argument("headless") #to run the browser in headless mode, without opening the browser window

chrome_options.add_argument("--ignore-certificate-errors") #to ignore certificate errors while running the browser 

driver = webdriver.Chrome(options=chrome_options) #adding the options to the driver to run the browser in headless mode
driver.implicitly_wait(2)

driver.get("https://rahulshettyacademy.com/AutomaionPractice/")
driver.execute_script("window.scrollBy(0, 600);") #scrolling down the page by 600 pixels
driver.execute_script("window.scrollBy(0, -600);") #scrolling up the page by 600 pixels

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);") #scrolling to the bottom of the page

driver.get_screenshot_as_file("screen.png") #taking screenshot of the page and saving it as screen.png
