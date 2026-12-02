# Speethon 🚀

**Speed + Python** — same syntax as Python, file extension `.sp`

---

## Download

### Way 1 — ZIP (available now)

1. Open: **https://github.com/Nexus-Products-ofc/speethon**
2. Click the green button **Code**
3. Click **Download ZIP**
4. Extract the folder
5. Open the folder in VS Code

Run a file:

```bash
python src/main.py Example.sp
```

Install VS Code language support:

1. `Ctrl+Shift+P`
2. **Extensions: Install from Location...**
3. Select the folder `vscode-extension`

Then open any `.sp` file and press **F5** or the Play button.

---

### Way 2 — Release (.exe) — after you run the build once

1. Open **Actions**: https://github.com/Nexus-Products-ofc/speethon/actions
2. Click **Build and Release**
3. Click **Run workflow** → **Run workflow**
4. Wait until it finishes (green check)
5. Open **Releases**: https://github.com/Nexus-Products-ofc/speethon/releases
6. Download:
   - `speethon.exe` (Windows)
   - `speethon-0.1.0.vsix` (VS Code extension)

Use:

```bat
speethon.exe MeuPrograma.sp
```

Install the `.vsix` in VS Code:
`Ctrl+Shift+P` → **Extensions: Install from VSIX...**

---

## Links

| What | Link |
|------|------|
| Repository | https://github.com/Nexus-Products-ofc/speethon |
| Download ZIP | https://github.com/Nexus-Products-ofc/speethon/archive/refs/heads/main.zip |
| Actions (build exe) | https://github.com/Nexus-Products-ofc/speethon/actions |
| Releases | https://github.com/Nexus-Products-ofc/speethon/releases |

---

## Write code (like Python)

```python
print("Hello from Speethon!")

def add(a, b):
    return a + b

print(add(10, 20))
```

Save as `hello.sp` and run.

---

## License

MIT
