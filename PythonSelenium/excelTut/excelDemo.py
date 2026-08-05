import openpyxl
from openpyxl import cell
#openpyxl is a Python library for reading and writing Excel files (with the .xlsx extension). It allows you to create, modify, and extract data from Excel spreadsheets programmatically.
#book1=openpyxl.load_workbook("Book1.xlsx") #loading the excel file
book1=openpyxl.load_workbook("C:\\Users\\240100022025\\OneDrive - CGM\\Book1.xlsx") #loading the excel file
sheet1=book1.active #getting the active sheet of the excel file

dict ={}
cell =sheet1.cell(row=1, column=1) #cell is a method of the sheet object that allows you to access a specific cell in the sheet by specifying its row and column numbers. The row and column numbers are 1-based, meaning that the first row and first column are numbered 1, not 0.
print(cell.value) #printing the value of the cell
sheet1.cell(row=1, column=2).value="firstname" #setting the value of the cell at row 1, column 2 to "firstname"
print(sheet1.cell(row=1, column=2).value) #printing the value of the cell at row 1, column 2

print(sheet1.max_row) #printing the maximum number of rows in the sheet
print(sheet1.max_column) #printing the maximum number of columns in the sheet
print(sheet1["A1"].value) #printing the value of the cell at 

for i in range(1, sheet1.max_row + 1): #iterating through the rows of the sheet & +1 for going to last row as range function is exclusive of the last number
    if sheet1.cell(row=i, column=1).value=="TC1": #checking if the value of the cell at the current row and column 1 is "Name"
        for j in range(2, sheet1.max_column + 1): #iterating through the columns of the sheet
           # print(sheet1.cell(row=i, column=j).value) #printing the value of the cell at the current row and column
           dict[sheet1.cell(row=1, column=j).value] = sheet1.cell(row=i, column=j).value #adding the value of the cell at the current row and column to the dictionary with the key as the value of the cell at the next row and same column

print(dict) #printing the dictionary