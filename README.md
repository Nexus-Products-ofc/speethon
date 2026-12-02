# Speethon 🚀

**Same workflow as Python.** Different file extension (`.sp`).

---

## Install (once)

### Option A — From source (works now)

1. Download ZIP: https://github.com/Nexus-Products-ofc/speethon  
   (**Code → Download ZIP**)
2. Extract the folder
3. Open that folder in **VS Code**
4. Install the Speethon extension:
   - `Ctrl+Shift+P` → **Extensions: Install from Location...**
   - Select the folder `vscode-extension`

Done.

### Option B — Single `.exe` (after first Release build)

1. Download `speethon.exe` from [Releases](https://github.com/Nexus-Products-ofc/speethon/releases)
2. Download `speethon-0.1.0.vsix` from the same page
3. Install the extension: `Ctrl+Shift+P` → **Extensions: Install from VSIX...**
4. Put `speethon.exe` somewhere on your PATH (optional)

---

## Daily use (exactly like Python)

| Python | Speethon |
|--------|----------|
| Create `app.py` | Create `app.sp` |
| Write Python code | Write the **same** code |
| Run | Run |

### Write

```python
print("Hello")

def add(a, b):
    return a + b

print(add(2, 3))
```

### Run in VS Code

With a `.sp` file open:

- Click the **Play** button in the editor title bar  
  **or**
- Press **F5**  
  **or**
- Press **Ctrl+Shift+R**  
  **or**
- Terminal:

```bash
python src/main.py app.sp
# after Release:
speethon.exe app.sp
```

---

## That's the whole flow

1. Install once  
2. Create `.sp`  
3. Write like Python  
4. Press **F5** / Play  

Same idea as Python. Only the extension and the runner change.

---

## Docs

- [Installation](docs/installation.md)
- [Language](docs/language.md)
- [How to publish .exe](docs/release.md)

## License

MIT
