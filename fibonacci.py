def fibonacci(n):
    if n <=1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
numbers = 10
for i in range(numbers):
    print(fibonacci(i), end=" ")
