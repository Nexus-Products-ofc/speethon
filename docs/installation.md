# Installation — same idea as Python

## 1. Get Speethon

Download ZIP from GitHub and extract:  
https://github.com/Nexus-Products-ofc/speethon

## 2. Open in VS Code

**File → Open Folder** → select the `speethon` folder

## 3. Install language support (once)

1. `Ctrl+Shift+P`
2. **Extensions: Install from Location...**
3. Choose the folder `vscode-extension`

After this:
- `.sp` files are recognized as **Speethon**
- Syntax colors work
- **Play** button / **F5** / **Ctrl+Shift+R** runs the file

## 4. Use it every day (like Python)

1. Create `hello.sp`
2. Write normal Python-style code
3. Press **F5** or click the Play icon

```python
print("Hello from Speethon!")
```

## Terminal (optional)

```bash
python src/main.py hello.sp
```

When the Release `.exe` exists:

```bash
speethon.exe hello.sp
```

---

## Compared to Python

| Step | Python | Speethon |
|------|--------|----------|
| Install | Python installer | This repo + extension |
| File | `.py` | `.sp` |
| Code | Python | Same syntax |
| Run in VS Code | Play / F5 | Play / F5 / Ctrl+Shift+R |
| Terminal | `python file.py` | `python src/main.py file.sp` |
