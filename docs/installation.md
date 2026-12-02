# Installation & Usage Guide

Speethon is designed to feel exactly like Python.

---

## 1. Download Speethon

### Option A — Download ZIP (easiest)

1. Open: [https://github.com/Nexus-Products-ofc/speethon](https://github.com/Nexus-Products-ofc/speethon)
2. Click the green **Code** button
3. Click **Download ZIP**
4. Extract the ZIP anywhere you want (example: `Documents/speethon`)

### Option B — Git

```bash
git clone https://github.com/Nexus-Products-ofc/speethon.git
cd speethon
```

---

## 2. Requirements

You only need **Python 3.10+** installed.

- Windows: https://www.python.org/downloads/
- macOS / Linux: usually already installed, or use your package manager

Check if Python is installed:

```bash
python3 --version
# or on Windows:
python --version
```

---

## 3. Open in VS Code (recommended)

1. Open **Visual Studio Code**
2. Click **File → Open Folder**
3. Select the `speethon` folder you downloaded
4. Create a new file: `Example.sp` (or open the existing one)

### Write code exactly like Python

```python
print("Hello from Speethon!")

name = "Speethon"
print("Language:", name)

def add(a, b):
    return a + b

print(add(10, 20))
```

### How to run inside VS Code

1. Open the Terminal in VS Code (`Ctrl + `` ` or View → Terminal)
2. Run:

```bash
python3 src/main.py Example.sp
```

Or on Windows:

```bash
python src/main.py Example.sp
```

---

## 4. Quick Test

After downloading, run this:

```bash
python3 src/main.py Example.sp
```

You should see output like:

```
Hello from Speethon!
This looks exactly like Python
Language: Speethon
...
```

---

## 5. Interactive Mode (REPL)

Just like Python:

```bash
python3 src/main.py
```

Then type code:

```
speethon> print("Hello")
Hello
speethon> x = 10
speethon> print(x * 2)
20
speethon> exit
```

---

## Tips for VS Code

- Install the official **Python** extension (by Microsoft) — it helps with syntax highlighting even on `.sp` files.
- You can associate `.sp` files with Python syntax:
  1. Open a `.sp` file
  2. Click the language mode in the bottom right (it may say "Plain Text")
  3. Select **Python**

This way your Speethon code gets full Python coloring and basic IntelliSense.

---

## Summary (like Python)

| Step | Python | Speethon |
|------|--------|----------|
| Download | python.org | GitHub (this repo) |
| File extension | `.py` | `.sp` |
| Write code | normal Python | **exactly the same** |
| Run | `python file.py` | `python3 src/main.py file.sp` |
| Editor | VS Code / any | VS Code / any |

---

Need help?  
Open a discussion: https://github.com/Nexus-Products-ofc/speethon/discussions
