
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

#click on column header to sort the table
driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
#collect all the web elements into list
column=driver.find_elements(By.XPATH, "//tr/td[1]") #collecting
#sort the list and compare with the original list to check if the column is sorted or not

column_texts = [col.text for col in column] #extracting text from web elements
sorted_column_texts = sorted(column_texts) #sorting the list
assert column_texts == sorted_column_texts #comparing the original list with the sorted list

#original way of extracting text from web elements
# column_texts = []
# for col in column:
#   column_texts.append(col.text) #extracting text from web elements
# original_column_texts = column_texts.copy() #copying the original list to another list
# column_texts.sort() #sorting the list
# assert column_texts == original_column_texts #comparing the original list with the sorted list
