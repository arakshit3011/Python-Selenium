
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.implicitly_wait(2) #global wait, applies to all elements, if element is found before 5 seconds, it will continue execution, if not found in 5 seconds, it will throw NoSuchElementException
wait = WebDriverWait(driver, 10)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

driver.find_element(By.CSS_SELECTOR, "input.search-keyword").send_keys("ber")
wait.until(EC.presence_of_all_elements_located((By.XPATH, "//div[@class='products']/div")))
results = driver.find_elements(By.XPATH, "//div[@class='products']/div") #list of elements, implicit wait returns empty list if not found, explicit wait throws exception if not found
count = len(results)
assert count > 0

expectedList = ["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]
actualList = []
for fruit in results:
    fruitName = fruit.find_element(By.XPATH, "h4").text
    actualList.append(fruitName)
    fruit.find_element(By.XPATH, "div/button").click() #chaining of xpath from parent to child(results to fruit)

driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.XPATH, "//input[@placeholder='Enter promo code']").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()
wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span.promoInfo"))) #explicit wait, waits for the element to be present in the DOM, if not found in 10 seconds, it will throw TimeoutException

print(driver.find_element(By.CSS_SELECTOR, "span.promoInfo").text)
#driver.find_element(By.XPATH, "//button[text()='Place Order']").click()

#summation of all the prices of the products in the cart, to verify if the total amount is correct
prices = driver.find_elements(By.XPATH, "//tr/td[5]/p")
totalSum = 0
for price in prices:
    totalSum += int(price.text)
print(totalSum)
assert totalSum == int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text) #assert to verify if the total amount is correct, if not, it will throw AssertionError

#to verify if the actual list of fruits added to the cart is same as the expected list of fruits
assert expectedList == actualList

#to verify after discount, the total amount is less than the total amount before discount
discountedAmt=float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
assert totalSum > discountedAmt
