import pandas as pd

# ✅ Load CSV file into a DataFrame
coffee_df = pd.read_csv('./warmup-data/coffee.csv')

# ✅ Preview the first 5 rows of the DataFrame
print(coffee_df.head())

# 📝 --- LOC Examples: Label-based indexing (row/column by name) ---

# ✅ Get first row as Series (row 0)
loc = coffee_df.loc[0]

# ✅ Get multiple rows by index labels (0, 1, 2)
loc1 = coffee_df.loc[[0, 1, 2]]

# ✅ Get rows 0 to 2 (3 excluded because loc is inclusive)
loc2 = coffee_df.loc[0:2]

# ✅ Get rows 5 to 8 with only 'Day' and 'Units Sold' columns
loc3 = coffee_df.loc[5:8, ['Day', 'Units Sold']]

# ✅ Get rows 5 to 8 for only 'Day' column
loc4 = coffee_df.loc[5:8, 'Day']
# edit the value
# coffee_df.loc[1:3,'Units Sold']=10

# ✅ Get all rows but only 'Day' and 'Units Sold' columns
loc5 = coffee_df.loc[:, ['Day', 'Units Sold']]

print(loc)
print(loc1)
print(loc2)
print(loc3)
print(loc4)
print(loc5)

# 📝 --- ILOC Examples: Position-based indexing (by row/column number) ---
print(coffee_df.iloc[:, [0]])             # Only first column
print(coffee_df.iloc[0:3, 0:2])           # First 3 rows, first 2 columns
print(coffee_df.iloc[-1])                 # Last row

# ✅ Get all rows but only column at index 0 (e.g. 'Day')
iloc = coffee_df.iloc[:, [0]]
print(iloc)

# ✅ Get first 3 rows and first 2 columns
print(coffee_df.iloc[0:3, 0:2])

# ✅ Get last row
print(coffee_df.iloc[-1])

# ✅ Filter rows where Units Sold > 30
filtered = coffee_df[coffee_df['Units Sold'] > 30]
print(filtered)
# sort  
sortedA =coffee_df.sort_values('Units Sold')
sortedB =coffee_df.sort_values('Units Sold',ascending=True)
sorted =coffee_df.sort_values('Units Sold',ascending=False)
sortedC =coffee_df.sort_values(['Units Sold','Coffee Type'],ascending=False)
print(sorted)
print(sortedA)
print(sortedB)
print(sortedC)
'''
# ✅ Add a new column (e.g., revenue = Units Sold * Unit Price)
coffee_df['Revenue'] = coffee_df['Units Sold'] * coffee_df['Unit Price']
print(coffee_df.head())

# ✅ Group by 'Day' and get average units sold
grouped = coffee_df.groupby('Day')['Units Sold'].mean()
'''
# ✅ Filter rows where Units Sold > 30
filtered = coffee_df[coffee_df['Units Sold'] > 30]
print(filtered)

# ✅ Add revenue using fixed unit prices (no need for Unit Price column)
unit_prices = {'Espresso': 3.0, 'Latte': 4.0}
coffee_df['Revenue'] = coffee_df.apply(
    lambda row: unit_prices.get(row['Coffee Type'], 0) * row['Units Sold'], axis=1
)
print(coffee_df.head())

# ✅ Group by 'Day' and get average units sold
grouped = coffee_df.groupby('Day')['Units Sold'].mean()
print("Avg units sold per day:\n", grouped)

# ✅ Filter only espresso sales
espresso_sales = coffee_df[coffee_df['Coffee Type'] == 'Espresso']
print("Espresso sales:\n", espresso_sales)

# ✅ Total units sold per day
grouped_sales = coffee_df.groupby('Day')['Units Sold'].sum()
print("Total units sold per day:\n", grouped_sales)

# ✅ Units sold by day and type
combo_group = coffee_df.groupby(['Day', 'Coffee Type'])['Units Sold'].sum()
print("Units sold by day and type:\n", combo_group)

# ✅ Average revenue per coffee type
avg_revenue = coffee_df.groupby('Coffee Type')['Revenue'].mean()
print("Average revenue per coffee type:\n", avg_revenue)

# ✅ Pivot table summary
pivot = coffee_df.pivot_table(
    values='Units Sold',
    index='Day',
    columns='Coffee Type',
    aggfunc='sum',
    fill_value=0
)
print("Pivot table:\n", pivot)



# result = pd.read_parquet('./data/results.parquet')
# print(result.values)
# print(result.head)

# olympics_data = pd.read_excel('./data/olympics-data.xlsx', sheet_name="results")
# print(olympics_data.values)
# print(olympics_data.head())

