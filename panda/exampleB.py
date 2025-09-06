import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "City": ["NY", "LA", "NY", "SF"]
})

print(df.head())            # First 5 rows
print(df.tail(2))           # Last 2 rows
print(df.shape)             # (rows, columns)
print(df.columns)           # Column names
print(df.index)             # Row index
print(df.dtypes)            # Data types
print(df.info())            # Summary info
print(df.describe())        # Stats summary (numeric)

print(df['Age'].mean())     # Column mean
print(df['Age'].max())      # Column max
print(df['Age'].min())      # Column min
print(df['Age'].sum())      # Column sum
print(df['Age'].unique())   # Unique values
print(df['City'].value_counts())  # Count of each value

print(df.isnull())          # Detect missing values
print(df.dropna())          # Drop rows with NaN
print(df.fillna(0))         # Fill NaN with 0

print(df.sort_values('Age'))       # Sort by column
print(df.sort_values('Age', ascending=False))  # Desc sort

print(df[df['Age'] > 30])   # Filter rows

print(df.groupby('City').mean())  # Group by + mean
print(df.groupby('City').count()) # Group by + count

print(df.set_index('Name'))       # Set index
print(df.reset_index())           # Reset index

print(df.rename(columns={"Age": "Years"}))  # Rename column

print(df.drop('City', axis=1))    # Drop column
print(df.drop(1))                 # Drop row by index

print(df.apply(len))              # Apply function to columns
