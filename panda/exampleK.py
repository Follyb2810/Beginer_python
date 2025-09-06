import pandas as pd

# ✅ Load athlete bios data from CSV
bios = pd.read_csv('./data/bios.csv')
print(bios.head())

bios_new = bios.copy()
bios_new['first_name']=bios['name'].str.split(' ').str[0]
bios_new.query('first_name == "Keith')
bios_new.info()
bios_new['born_datetime'] =pd.to_datetime(bios_new['born_date'])
bios_new['born_year'] = bios_new['born_datetime'].dt.year
bios_new[['born_year','name']]

bios['height_catrgory'] =bios['height_cm'].apply(lambda x :'Short' if x<165 else ('Average' if x < 185 else 'Tall'))