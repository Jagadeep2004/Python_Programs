def sumOddEven(values):
    even = 0;odd = 0
    for i in range(len(values)):
        if(values[i]%2 == 0):
            even+=values[i]
        else:
            odd+=values[i]
    print("Even Sum :",even)
    print("Odd Sum :",odd)

list = []
i = 0
while(True):
    val = int(input("Enter number : "))
    if val == -1:
        break
    list.append(val)
    i+=1
sumOddEven(list)