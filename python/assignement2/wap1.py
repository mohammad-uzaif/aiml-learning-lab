salary = int(input("Enter Your Salary :"))

if salary < 30000:
    print("Tax rate is = 5%")
elif salary >= 30000 and salary <=70000:
    print("Tax rate is = 15%")
elif salary > 70000:
    print("Tax rate is = 25%")
else:
    print("Inter Valid Entity")