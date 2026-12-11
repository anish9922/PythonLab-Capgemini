nominated = {"Rahul","Priya", "Amit","Shweta","Kiran"} 
attended = {"Rahul","Amit","Shweta", "Vikas"} 

print("Total unique Nominated Employees: ",len(nominated))

print("Employees who attended: ", attended)

print("Employees who were nominated but absent: ", nominated - attended)

print("Employees who attended without being nominated: ", attended - nominated)