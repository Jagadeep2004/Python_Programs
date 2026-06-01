str = input("Enter string : ")

lowerStr=""
upperStr=""

for i in range(len(str)):
    if str[i].upper():
        lowerStr += str[i]
    else:
        upperStr += str[i]

print(lowerStr+upperStr)