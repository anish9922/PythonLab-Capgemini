# # 1.Example: Handle Missing File 
# try:
#     with open("application.log", "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("Error: File does not exist") 

# 2. Checking Whether a File Exists 
from pathlib import Path 
file_path = Path("employee.txt") 
if file_path.is_file(): 
    print("File Exists") 
else: 
    print("File Does Not Exist") 
