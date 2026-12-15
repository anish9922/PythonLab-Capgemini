# Local Scope: The variable 'message' is defined within the function 'display' and can only be accessed within that function.
def display():
    message1 = "Hello, World!"
    print(message1)
display()

# Global Scope: The variable 'message' is defined in the global scope and can be accessed from anywhere in the code.
message2 = "Hello, Global Scope!"
def display_global():
    print(message2)

display_global()
print(message2)