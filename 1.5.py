#Write a Python program to calculate the nth fibonacci number using a function
def fibonacci(n):
    if n <= 0:
        return "Input should be a positive integer"
    elif n == 1:
        return 0  # First Fibonacci number
    elif n == 2:
        return 1  # Second Fibonacci number
    else:
        a, b = 0, 1
        for _ in range(2,n):
            a, b = b, a + b
        return b
#Input: Get nth number from user
n = int(input("Enter the position (n): "))
#Output: Show result
print(f"The {n}th Fibonacci number is: {fibonacci(n)}")
