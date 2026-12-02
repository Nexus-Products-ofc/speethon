# Speethon Language Guide

Speethon aims for **Python 3 compatible syntax**. The current prototype supports a solid subset.

---

## Comments

```python
# This is a comment
print("Hello")  # inline comment
```

## Variables

```python
x = 10
name = "Speethon"
pi = 3.14159
flag = True
nothing = None
```

## Basic Types

- Integers and floats
- Strings (`"..."`)
- Booleans (`True`, `False`)
- `None`

## Operators

```python
# Arithmetic
a + b, a - b, a * b, a / b, a % b

# Comparison
a == b, a != b, a < b, a <= b, a > b, a >= b

# Logical
a and b, a or b, not a
```

## Print

```python
print("Hello")
print(42)
print(a + b)
```

## If / Elif / Else

```python
x = 10

if x > 20:
    print("big")
elif x > 5:
    print("medium")
else:
    print("small")
```

## While Loop

```python
i = 0
while i < 5:
    print(i)
    i = i + 1
```

## Functions

```python
def add(a, b):
    return a + b

print(add(3, 4))   # 7
```

### Recursion

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
```

## Built-in Functions

| Function | Description |
|----------|-------------|
| `print(...)` | Print values |
| `range(n)` / `range(start, stop)` | Create a range |
| `len(x)` | Length |
| `int(x)`, `float(x)`, `str(x)` | Type conversion |
| `abs(x)`, `min(...)`, `max(...)`, `sum(...)` | Math helpers |

---

## What is NOT supported yet

- Lists, dictionaries, sets, tuples
- `for` loops
- List comprehensions
- Classes and objects
- Modules / `import`
- Exceptions (`try` / `except`)
- Decorators, generators, async

These are planned for future versions.

---

## File Extension

Use the extension **`.sp`** for Speethon source files.

```bash
python3 src/main.py my_program.sp
```
