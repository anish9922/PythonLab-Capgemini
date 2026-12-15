# Deleting a File 
from pathlib import Path 
file_path = Path("sample.txt") 
if file_path.is_file(): 
	file_path.unlink() 
	print("File Deleted") 
else: 
	print("File Not Found")
