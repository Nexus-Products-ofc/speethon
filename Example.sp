# Example.sp
# Write Speethon code exactly like Python

print("Hello from Speethon!")
print("This looks exactly like Python")

# Variables
name = "Speethon"
version = 0.1
print("Language:")
print(name)
print("Version:")
print(version)

# Math
a = 15
b = 7
print("Sum:")
print(a + b)
print("Multiplication:")
print(a * b)

# If / Else
if a > b:
    print("a is bigger")
else:
    print("b is bigger")

# While loop
print("Counting to 5:")
i = 1
while i <= 5:
    print(i)
    i = i + 1

# Function
def greet(person):
    return "Hello, " + person + "!"

print(greet("World"))

# Recursive function
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("5! =")
print(factorial(5))
