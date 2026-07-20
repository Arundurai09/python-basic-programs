#5. Sum of First N Natural Numbers Using While Loop
n = int(input("Enter N: "))
i = 1
sum = 0
while i <= n:
    sum += i
    i += 1
print("Sum =", sum)