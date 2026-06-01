def OddSum():
    oddSum = 0
    for i in range(1,1001):
        if i % 2 != 0:
            oddSum += i
    return oddSum

def EvenSum():
    evenSum = 0
    for i in range(1,1001):
        if i % 2 == 0:
            evenSum += i
    return evenSum

def absDiff():
    odd = OddSum()
    even = EvenSum()

    print(f"The sum of odd numbers from 1 to 1000 is: {odd}")
    print(f"The sum of even numbers from 1 to 1000 is: {even}")
    print(f"The absolute difference between the two sums is: {abs(odd-even)}")

absDiff()