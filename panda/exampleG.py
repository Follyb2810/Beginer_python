import pandas as pd

url = 'https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)'
tables = pd.read_html(url)

print(f"Found {len(tables)} tables")
print(tables[0].head())  # Display first table

tables = pd.read_html('example.html')
df = tables[0]  # Gets the first <table> found
print(df)

html = '''
<table>
  <tr><th>Name</th><th>Age</th></tr>
  <tr><td>Alice</td><td>24</td></tr>
  <tr><td>Bob</td><td>30</td></tr>
</table>
'''

df = pd.read_html(html)[0]
print(df)
