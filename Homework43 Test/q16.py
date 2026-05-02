salary = {
    "Accountant": 100000,
    "Art Teacher": 20000,
    "Surgeon": 300000
}
bob = str(input("What other jobs do you know the salary of?"))
money = int(input("What is the salary of the job"))
salary[bob] = money
print(f"The job salary roster is {salary}")