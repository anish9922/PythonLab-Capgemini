# # 1. Reading CSV Files 
# import csv
# with open("students.csv", "r", newline="", encoding="utf-8") as file:
# 	reader = csv.reader(file)
# 	for row in reader:
# 		print(row)

# 2. Writing CSV Files 
import csv 
students = [ 
	["Name", "Python", "SQL", "Linux"],
	["Rahul", 85, 90, 80],
	["Priya", 75, 65, 70],
	["Amit", 95, 92, 88]
] 
with open("students.csv", "w", newline="", encoding="utf-8") as file: 
	writer = csv.writer(file)
	writer.writerows(students)
