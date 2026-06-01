str = input("Enter the string : ")
symbols = "!@#$%^&*"

for i in range(len(str)):
    if str[i] in symbols:
        str = str.replace(str[i],"#")
print(str)