# Fibonacci with Speethon

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print("Fibonacci of 10:")
print(fib(10))

print("Fibonacci of 15:")
print(fib(15))
