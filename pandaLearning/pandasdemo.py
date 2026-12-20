import pandas as pd  
 
'''
s = pd.Series([10, 20, 30])
print(s)
 
print("Addition:")
print(s + 5)
 
print("Subtraction:")
print(s - 5)
 
print("Multiplication:")
print(s * 2)
 
print("Division:")
print(s / 2)
 
print("Sum:", s.sum())
 
print("Average:", s.mean())
 
print("Maximum:", s.max())
 
print("Minimum:", s.min())
 
print("Count:", s.count())
 
print("Sorting:")
print(s.sort_values())
'''
data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Age": [25, 30, 28],
    "Salary": [50000, 60000, 70000]
}
 
df = pd.DataFrame(data)
 
print("Employee Details:")
print(df)
 
print("Info")
print(df.info())
 
print("Describe")
print(df.describe())
 
print("\nFirst 2 Records:")
print(df.head(2))
 
print("\nLast 2 Records:")
print(df.tail(2))
 
print("\nAverage Salary:")
print(df["Salary"].mean())
 
print("\nHighest Salary:")
print(df["Salary"].max())
 
print("\n check null entries:")
print(df.isnull())
 
 