n = int(input("Enter the number: "))
fact = 1
if n == 0:
    print(f"factorial of {n} is 1")
elif n < 0:
    print("Factorial does not exist for negative numbers")
else:
    for i in range(1,n+1):
        fact = fact * i
    print(f"factorial of {n} is {fact}")
