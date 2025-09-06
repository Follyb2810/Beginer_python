import numpy as np
import pandas as pd

a = np.array([1, 2, 3, 4])
print(a)

df = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7, 8, 9]], columns=["A", "B", "C"], index=['x', 'y', 'x'])

print('DataFrame:')
print(df)

print('Head:')
print(df.head())  # or df.head(2) to see top 2 rows

print('Count:')
print(df.count())  # ✅ fixed

print('Columns:')
print(df.columns)

print('Index:')
print(df.index)

print('Info:')
print(df.info())

print('Describe:')
print(df.describe())

print('unoque')
print(df.nunique)
print('shape')
print(df.shape)
print('size')
print(df.size)