num = int(input("Enter your number"))
for i in range(1,11):
    answer = num * i
    if answer % 2 == 0:
        print(f"{i} * {num} is equal to {answer}")
