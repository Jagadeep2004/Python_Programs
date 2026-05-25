def isPrime(num):
    count = 0
    for i in range(1,num*2+1):
        if num % i == 0:
            count += 1
    if count < 3:
        return True
    else:
        return False

def printPrime(num1,num2):
    for i in range(num1,num2+1):
        if(isPrime(i)):
            if i == 1:
                continue
            print(i)

num1 = int(input("Enter num1 :"))
num2 = int(input("Enter num2 :"))

if(num1 < num2):
    printPrime(num1,num2)
else:
    printPrime(num2,num1)