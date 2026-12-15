# Reading Data from a File 
file = open("student.txt","r")
# 1
# print(file.read())
# 2
# print(file.readline())
# 3
print(file.readlines())
file.close()