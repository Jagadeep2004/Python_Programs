def findMax(list):
    max = list[0]
    for i in range(1,len(list)):
        if max < list[i]:
            max = list[i]
    return max


n = int(input("N : "))
list=[]
for i in range(0,n):
    val = int(input("Enter list value : "))
    list.append(val)
print(f"Maximum value among {len(list)} integers is",findMax(list))
