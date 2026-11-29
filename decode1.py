import pandas as pd 
data=pd.read_csv(r"C:/my python/pandas/Dataset for Data Analytics.csv")
print(data.isnull().sum())

print(data.describe())

print(data.info())

print(len(data))

print(data.fillna(data.mode()))

print(data.dropna())

print(data.duplicated())

print(data.drop_duplicates())

print(data.shape)

print(data.size)

print(data.columns)

print(data['Date'])

print(data.dtypes)

data['Formatted Date']=pd.to_datetime(data['Date'],format='mixed',errors='coerce')

print(data['Formatted Date'])
