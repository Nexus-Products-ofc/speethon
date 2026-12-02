# Speethon 🚀

**Speed + Python**

> Python syntax. Near-native performance (long-term goal).

Speethon is a programming language with **Python-compatible syntax**, designed from the ground up for high performance using the same techniques that make Java fast: **bytecode + aggressive JIT compilation** (inspired by HotSpot).

> **Current status (v0.1.0)**: Working tree-walk interpreter prototype written in Python.  
> The real speed (JIT) is the long-term goal.

---

## Quick Start

### Requirements
- Python 3.10+

### Run examples

```bash
git clone https://github.com/Nexus-Products-ofc/speethon.git
cd speethon

# Run examples
python3 src/main.py examples/hello.sp
python3 src/main.py examples/fibo.sp
python3 src/main.py examples/loop.sp

# Interactive REPL
python3 src/main.py
```

### Hello World

```python
print("Hello, Speethon!")
print("Welcome to the fast Python")
```

### Fibonacci

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(10))   # 55
```

### Loop

```python
sum = 0
i = 1
while i <= 100:
    sum = sum + i
    i = i + 1
print(sum)       # 5050
```

---

## Documentation

| Document | Description |
|----------|-------------|
| [Installation](docs/installation.md) | How to download and install |
| [Language Guide](docs/language.md) | Syntax and features |
| [Benchmarks](docs/benchmarks.md) | Speed tests and results |
| [Roadmap](docs/roadmap.md) | Future plans (bytecode + JIT) |

---

## Features (v0.1.0)

- [x] Full lexer with Python-style indentation
- [x] Recursive descent parser
- [x] Tree-walk interpreter
- [x] Variables and assignment
- [x] Arithmetic and comparison operators
- [x] `if` / `elif` / `else`
- [x] `while` loops
- [x] Functions + recursion
- [x] `print`, `return`
- [x] Builtins: `range`, `len`, `int`, `str`, `float`, `abs`, `min`, `max`, `sum`
- [ ] Lists and dictionaries
- [ ] `for` loops
- [ ] Classes / OOP
- [ ] Own bytecode VM
- [ ] **JIT compilation** (the main goal)

---

## Project Structure

```
speethon/
├── src/
│   ├── lexer.py
│   ├── parser.py
│   ├── interpreter.py
│   └── main.py
├── examples/
├── tests/
├── docs/
├── benchmarks/
└── README.md
```

---

## Running Tests

```bash
python3 tests/test_basic.py
```

---

## Community & Forum

We use **GitHub Discussions** as the official forum.

🔗 [Open Discussions](https://github.com/Nexus-Products-ofc/speethon/discussions)

Feel free to ask questions, share ideas, report bugs or propose features.

---

## License

MIT License — see [LICENSE](LICENSE)

---

Made with ⚡ by people who love Python but want it to be fast.
