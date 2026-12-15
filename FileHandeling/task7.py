# File Pointer: tell() and seek() 
# Python maintains a file position that determines where the next read or write operation occurs. 

with open("sample.txt", "w", encoding="utf-8") as file: 
    file.write("Python Programming") 
with open("sample.txt", "rb") as file: 
    print(file.tell()) 
    print(file.read(6)) 
    print(file.tell()) 
with open("sample.txt", "rb") as file: 
    print(file.read(6)) 
    file.seek(0) 
    print(file.read(6)) 

