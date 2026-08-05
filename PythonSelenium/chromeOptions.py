
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options= webdriver.ChromeOptions()
chrome_options.add_argument("--start-maximized") #to start the browser in maximized mode
#for more options, refer to https://peter.sh/experiments/chromium-command-line-switches/
driver = webdriver.Chrome(options=chrome_options) #to add the options to the driver to start the browser in maximized mode
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

