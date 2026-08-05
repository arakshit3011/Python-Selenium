from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.wait import WebDriverWait


driver = webdriver.Chrome() #to add the options to the driver to start the browser in maximized mode
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
driver.find_element(By.ID, "downloadButton").click() #to download the file
