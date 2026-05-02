salary = {
    "Accountant": 100000,
    "Art Teacher": 20000,
    "Surgeon": 300000
}
bob = input("What do you want to be when you grow up")
if bob in salary:
    print(f"Salary is {salary[bob]}")
else:
    print("That job is not in the list.")

