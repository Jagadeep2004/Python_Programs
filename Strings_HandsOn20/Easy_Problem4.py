str = input("Enter string : ")

for i in str.split(" "):
    if i.isalpha() or i.isnumeric():
        continue
    else:
        print(i)