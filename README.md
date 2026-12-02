# Speethon 🚀

**Speed + Python**

> Write code **exactly like Python**. Future goal: much faster.

Speethon uses the same syntax as Python. You just create a `.sp` file and write normal Python code.

---

## Get Started in 1 minute (like Python)

### 1. Download

Go to the repository and click **Code → Download ZIP**:  
https://github.com/Nexus-Products-ofc/speethon

Extract the folder anywhere.

### 2. Open in VS Code

1. Open **VS Code**
2. **File → Open Folder** → select the `speethon` folder
3. Create a new file called `Example.sp` (or open the one that already exists)

### 3. Write code (exactly like Python)

```python
print("Hello from Speethon!")

name = "Speethon"
print("Language:", name)

def add(a, b):
    return a + b

print(add(10, 20))
```

### 4. Run it

Open the terminal in VS Code (`Ctrl + `` `) and type:

```bash
python3 src/main.py Example.sp
```

(Windows: use `python` instead of `python3`)

That's it. Same feeling as Python.

---

## More examples

```bash
python3 src/main.py examples/hello.sp
python3 src/main.py examples/fibo.sp
python3 src/main.py examples/loop.sp
```

Interactive mode (REPL):

```bash
python3 src/main.py
```

---

## Documentation

| Document | Description |
|----------|-------------|
| [Installation & VS Code Guide](docs/installation.md) | Full download + VS Code steps |
| [Language Guide](docs/language.md) | What is supported |
| [Benchmarks](docs/benchmarks.md) | Speed tests |
| [Roadmap](docs/roadmap.md) | Future (bytecode + JIT) |

---

## Current Status (v0.1.0)

Working prototype with:

- Variables, arithmetic, comparisons
- `if` / `elif` / `else`
- `while` loops
- Functions + recursion
- `print` and basic builtins

Still missing (coming later): lists, `for` loops, classes, real JIT speed.

---

## Community

Forum: [GitHub Discussions](https://github.com/Nexus-Products-ofc/speethon/discussions)

---

## License

MIT

Made with ⚡ for people who love Python syntax.
