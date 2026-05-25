def add(num1,num2):
    print("Add :",num1+num2)
def subtract(num1,num2):
    print("Subtract :",abs(num1-num2))
def multiply(num1,num2):
    print("multiply :",num1*num2)
func = input("Enter operation : ")
num1 = int(input("Enter num1 : "))
num2 = int(input("Enter num2 : "))

if func == "add":
    add(num1,num2)
elif func == "subtract":
    subtract(num1,num2)
else:
    multiply(num1,num2)

