from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service


name="Abhishek"
service = Service(executable_path="C:\\chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.ID, "alertbtn").click()
alert = driver.switch_to.alert
alertText=alert.text
print(alertText)
assert name in alertText
alert.accept()
#alert.dismiss() --> to click on cancel button






