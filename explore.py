import pandas as pd

df = pd.read_csv("phishing.csv")

print("Shape:", df.shape)          
print("\nFirst 5 rows:")
print(df.head())                   

print("\nColumn names:")
print(df.columns.tolist())         

print("\nLabel counts:")
print(df.iloc[:, -1].value_counts()) 