import pandas as pd
import numpy as np

# ✅ Load coffee sales data into a DataFrame
coffee_df = pd.read_csv('./warmup-data/coffee.csv')

# ✅ Add a dummy 'price' column with a constant value (not used later)
coffee_df['price'] = 500

# ✅ Conditionally assign price:
#    - Espresso → 10
#    - Others (e.g., Latte) → 15
coffee_df['new_price'] = np.where(coffee_df['Coffee Type'] == 'Espresso', 10, 15)

# ⚠️ Drop the 'price' column (but you forgot to assign or use inplace=True, so this has no effect)
coffee_df.drop(columns='price')  # This line does not change the DataFrame

# ✅ Better: actually drop the column
# coffee_df.drop(columns='price', inplace=True)

# ✅ Calculate revenue: price × units sold
coffee_df['revenue'] = coffee_df['new_price'] * coffee_df['Units Sold']

# ✅ Rename 'new_price' to 'prices' for clarity
coffee_df = coffee_df.rename(columns={'new_price': 'prices'})

# ✅ Display first 5 rows
print(coffee_df.head())

# -------------------------
# 🔍 Additional Enhancements
# -------------------------

# ✅ Total revenue by coffee type
revenue_by_type = coffee_df.groupby('Coffee Type')['revenue'].sum()
print("\nTotal revenue by coffee type:\n", revenue_by_type)

# ✅ Day with highest revenue
max_day = coffee_df.groupby('Day')['revenue'].sum().sort_values(ascending=False).head(1)
print("\nDay with highest revenue:\n", max_day)

# ✅ Add a profit column (assume cost per unit: Espresso = 6, Latte = 9)
unit_cost = {'Espresso': 6, 'Latte': 9}
coffee_df['profit'] = coffee_df.apply(lambda row: (row['prices'] - unit_cost[row['Coffee Type']]) * row['Units Sold'], axis=1)
print("\nData with profit column:\n", coffee_df.head())

# ✅ Save updated DataFrame to CSV
coffee_df.to_csv('./warmup-data/coffee_updated.csv', index=False)
