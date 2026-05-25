def calcIncre(salary,appraisal):
    if(appraisal >= 1 and appraisal <= 4):
        return(salary*0.10 + salary)
    elif(appraisal >= 4.1 and appraisal <= 7):
        return(salary*0.25 + salary)
    elif(appraisal >= 7.1 and appraisal <= 10):
        return(salary*0.30 + salary)
    else:
        print("Invalid input")
    

salary = float(input("Enter Salary : "))
appraisal = float(input("Enter appraisal : "))
print("Appraisal :",calcIncre(salary,appraisal))
