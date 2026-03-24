import pandas as pd

df = pd.read_csv("iris.csv")

print("First 5 rows:")
print(df.head())

print("Dataset Info:")
print(df.info())

print("clsSummary:")
print(df.describe())