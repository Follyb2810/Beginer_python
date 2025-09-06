import pandas as pd
import csv
from openpyxl import load_workbook 
df = pd.read_excel('file.xlsx', engine='openpyxl')


wb = load_workbook('file.xlsx')
sheet = wb['Sheet1']
value = sheet['A1'].value
sheet['B1'] = 'Hello'
wb.save('file.xlsx')

import pandas as pd

# Sample data
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'London', 'Paris']
}


# Save to CSV file
df.to_csv('people.csv', index=False)  # index=False excludes the row numbers


# Sample data
rows = [
    ['Name', 'Age', 'City'],
    ['Alice', 25, 'New York'],
    ['Bob', 30, 'London'],
    ['Charlie', 35, 'Paris']
]

# Save to CSV file
with open('people.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(rows)

df = pd.read_csv('people.csv')
print(df)


