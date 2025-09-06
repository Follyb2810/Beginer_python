import pandas as pd

coffee_df =pd.read_csv('./warmup-data/coffee.csv')
print(coffee_df.values)
print(coffee_df.head)

result = pd.read_parquet('./data/results.parquet')
print(result.values)
print(result.head)

olympics_data = pd.read_excel('./data/olympics-data.xlsx', sheet_name="results")
print(olympics_data.values)
print(olympics_data.head)
