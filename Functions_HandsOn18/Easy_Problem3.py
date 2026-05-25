def calcHike(oldSalary,hike):
    newSalary = oldSalary + (oldSalary * hike/100)
    return newSalary

oldSalary = float(input("Enter old salary : "))
hike = int(input("Hike : "))

newSalary = calcHike(oldSalary,hike)
print(newSalary)