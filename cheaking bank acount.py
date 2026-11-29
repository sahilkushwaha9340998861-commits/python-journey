balance = 0

n = int(input("Enter number of transactions: "))

for i in range(n):
    data = input("Enter transaction (D/W amount): ").split()

    operation = data[0]
    amount = int(data[1])

    if operation == "D":
        balance += amount
    elif operation == "W":
        balance = amount

print("Net Amount:", balance)
