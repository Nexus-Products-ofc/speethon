# Installation Guide

Speethon is designed to feel like Python: one command + VS Code recognizes the language.

---

## 1. Download

1. Go to: https://github.com/Nexus-Products-ofc/speethon
2. Click **Code → Download ZIP**
3. Extract the folder (example: `Documents/speethon`)

---

## 2. Use the `speethon` command

### Linux / macOS

```bash
cd speethon
chmod +x bin/speethon

# Run a file
./bin/speethon Example.sp

# Or add to PATH (optional)
export PATH="$PATH:$(pwd)/bin"
speethon Example.sp
```

### Windows

```cmd
cd speethon
bin\speethon.bat Example.sp
```

You can also just use:

```bash
python src/main.py Example.sp
```

---

## 3. VS Code — Recognize Speethon language

There is a built-in VS Code extension in the repo.

### Install the extension (local)

1. Open VS Code
2. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
3. Type: **Extensions: Install from Location...**
4. Select the folder: `speethon/vscode-extension`

After that:
- Files with extension **`.sp`** are recognized as **Speethon**
- You get syntax highlighting (keywords, strings, functions, etc.)
- Indentation works like Python

### Alternative (quick)

If you don't want to install the extension:
1. Open any `.sp` file
2. Click the language in the bottom-right corner
3. Choose **Python**

This also gives good highlighting because Speethon syntax is almost identical to Python.

---

## 4. Write code like Python

Create a file `hello.sp`:

```python
print("Hello from Speethon!")

def add(a, b):
    return a + b

print(add(10, 20))
```

Run:

```bash
speethon hello.sp
# or
python src/main.py hello.sp
```

---

## Summary

| What you want              | How                                      |
|---------------------------|------------------------------------------|
| Single command            | `speethon file.sp` or `python src/main.py file.sp` |
| VS Code recognizes `.sp`  | Install `vscode-extension` folder        |
| Write code                | Exactly like Python                      |
| File extension            | `.sp`                                    |

---

Need help?  
https://github.com/Nexus-Products-ofc/speethon/discussions
