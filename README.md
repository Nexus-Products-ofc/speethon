# Speethon 🚀

**Speed + Python**

> Write code **exactly like Python**. One command to run. VS Code recognizes the language.

---

## Quick Start

### 1. Download

https://github.com/Nexus-Products-ofc/speethon  
→ **Code → Download ZIP** → Extract

### 2. Run (one command)

```bash
# Linux / macOS
./bin/speethon Example.sp

# Windows
bin\speethon.bat Example.sp

# Or simply:
python src/main.py Example.sp
```

### 3. VS Code recognizes `.sp`

1. Open VS Code
2. `Ctrl+Shift+P` → **Extensions: Install from Location...**
3. Select the folder `vscode-extension`

Now every `.sp` file has Speethon syntax highlighting.

---

## Write code like Python

Create `hello.sp`:

```python
print("Hello from Speethon!")

def add(a, b):
    return a + b

print(add(10, 20))
```

Run:

```bash
speethon hello.sp
```

---

## Documentation

- [Installation](docs/installation.md) — full guide
- [Language Guide](docs/language.md)
- [Benchmarks](docs/benchmarks.md)
- [Roadmap](docs/roadmap.md)

---

## Status (v0.1.0)

Working prototype:
- Variables, math, comparisons
- `if` / `elif` / `else`
- `while`
- Functions + recursion
- Basic builtins

Coming later: lists, `for`, classes, real JIT speed.

---

## License

MIT
