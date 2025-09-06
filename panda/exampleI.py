import pandas as pd

# ✅ Load athlete bios data from CSV
bios = pd.read_csv('./data/bios.csv')

# --- Basic Exploration (uncomment to explore) ---
# print(bios.values)         # All values as NumPy array
# print(bios.head())         # First 5 rows
# print(bios.tail())         # Last 5 rows
# print(bios.info())         # Schema and null counts

# ✅ Filter rows where height is greater than 215 cm (tall athletes)
locB = bios[bios['height_cm'] > 215]

# ✅ Same filter, but show only name and height
locC = bios[bios['height_cm'] > 215][['name', 'height_cm']]

# ✅ Tall athletes born in the USA
locD = bios[(bios['height_cm'] > 215) & (bios['born_country'] == 'USA')]

# ✅ Search for name containing "Keith" (case-sensitive)
locE = bios[bios['name'].str.contains('Keith')]

# ✅ Case-insensitive search for "Keith"
locF = bios[bios['name'].str.contains('Keith', case=False)]

# ✅ Search for names containing "Keith" or "patrick" (case-insensitive)
locG = bios[bios['name'].str.contains('Keith|patrick', case=False)]

# ✅ Use `query()` to filter by country
locH = bios.query('born_country == "USA"')

# ✅ Filter by country AND specific city using `query()`
locI = bios.query('born_country == "USA" and born_city == "Burlingame"')

# ✅ Show results of final query
print(locI)

# -------------------
# 🧠 Advanced Filtering & Operations
# -------------------

# ✅ Drop rows with missing height
cleaned = bios.dropna(subset=['height_cm'])

# ✅ Sort by tallest athletes
sorted_by_height = cleaned.sort_values(by='height_cm', ascending=False)
print("Top 5 tallest athletes:\n", sorted_by_height[['name', 'height_cm']].head())

# ✅ Count athletes per country (born_country)
country_counts = bios['born_country'].value_counts()
print("Athlete count by country:\n", country_counts.head())

# ✅ Fill missing weights with mean weight (optional)
bios['weight_kg'] = bios['weight_kg'].fillna(bios['weight_kg'].mean())

# ✅ Group by country and calculate average height
avg_height_by_country = bios.groupby('born_country')['height_cm'].mean().dropna().sort_values(ascending=False)
print("Avg height by country:\n", avg_height_by_country.head())

# ✅ Create a new column for BMI (if both height and weight exist)
bios['BMI'] = bios.apply(
    lambda row: row['weight_kg'] / ((row['height_cm'] / 100) ** 2)
    if pd.notnull(row['height_cm']) and pd.notnull(row['weight_kg']) else None,
    axis=1
)
print("BMI values:\n", bios[['name', 'height_cm', 'weight_kg', 'BMI']].head())

# ✅ Export filtered tall athletes to CSV
locC.to_csv('./data/tall_athletes.csv', index=False)
