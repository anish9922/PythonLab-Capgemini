import pandas as pd
 
df = pd.read_csv("employees_demo.csv")
 
print("Employee Details:")
print(df)
 
print("\nFirst 5 Records:")
print(df.head())
 
print("\nAverage Salary:")
print(df["Salary"].mean())
 
print("\nHighest Salary:")
print(df["Salary"].max())
 
print("\nSort by Salary:")
print(df.sort_values("Salary"))