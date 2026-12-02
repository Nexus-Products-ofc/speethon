# Installation Guide

## Requirements

- **Python 3.10 or higher**
- Git (optional, for cloning)

Speethon currently runs on top of Python (the interpreter is written in Python). No extra dependencies are required.

---

## Option 1 — Clone with Git (recommended)

```bash
git clone https://github.com/Nexus-Products-ofc/speethon.git
cd speethon
```

## Option 2 — Download ZIP

1. Go to: https://github.com/Nexus-Products-ofc/speethon
2. Click the green **Code** button → **Download ZIP**
3. Extract the ZIP file
4. Open a terminal inside the extracted folder

---

## Verify Installation

```bash
python3 src/main.py examples/hello.sp
```

You should see something like:

```
Hello, Speethon!
Welcome to the fast Python
...
[Speethon] Execution time: 0.00XXXX s
```

---

## Running Speethon

### Run a file

```bash
python3 src/main.py path/to/your_script.sp
```

### Interactive mode (REPL)

```bash
python3 src/main.py
# or
python3 src/main.py -i
```

Type Speethon code and press Enter. Type `exit` or `quit` to leave.

---

## Optional: Add to PATH (Linux / macOS)

Create a simple wrapper:

```bash
echo '#!/bin/bash
python3 /full/path/to/speethon/src/main.py "$@"' > ~/bin/speethon
chmod +x ~/bin/speethon
```

Then you can run:

```bash
speethon examples/hello.sp
speethon
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python3: command not found` | Install Python 3 from python.org or your package manager |
| `ModuleNotFoundError` | Make sure you are running from the project root or that `src/` is in the path |
| Indentation errors | Speethon uses Python-style indentation (spaces recommended) |

---

Need help? Open a discussion:  
https://github.com/Nexus-Products-ofc/speethon/discussions
