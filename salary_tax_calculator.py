salary = float(input("Enter Salary: "))

if salary <= 25000:
    tax = 0

elif salary <= 50000:
    tax = salary * 0.05

elif salary <= 100000:
    tax = salary * 0.10

else:
    tax = salary * 0.20

final_salary = salary - tax

print("Tax Amount =", tax)
print("Final Salary =", final_salary)