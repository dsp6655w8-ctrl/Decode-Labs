import pandas as pd
data=pd.read_csv(r"C:/my python/pandas/Dataset for Data Analytics.csv")

print(data.columns)
 
print(data.describe)
 
print(data.info())

print(data.dtypes)

print(data['OrderID'])

print(data['CustomerID'])

print(data['Quantity'].median())

print(data['Quantity'].mode())

print(data['Quantity'].mean())


print(data['UnitPrice'].median())


print(data['UnitPrice'].mode())


print(data['UnitPrice'].mean())

print(data['ItemsInCart'].mean())

print(data['ItemsInCart'].mode())

print(data['ItemsInCart'].median())

print(data['TotalPrice'].median())

print(data['TotalPrice'].mean())

print(data['TotalPrice'].mode())
