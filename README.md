# Speethon 🚀

**Speed + Python**

Write code **exactly like Python**. Download the `.exe` and run. VS Code recognizes `.sp` files.

---

## Download (ready to use)

Go to **Releases**:

🔗 https://github.com/Nexus-Products-ofc/speethon/releases

There you will find:

| File | What it is |
|------|------------|
| `speethon.exe` | Windows — just download and run |
| `speethon` | Linux binary |
| `speethon-0.1.0.vsix` | VS Code language extension |

### Windows

1. Download `speethon.exe`
2. Put it in any folder (or add to PATH)
3. Open terminal:

```bat
speethon.exe MeuPrograma.sp
```

### VS Code extension

1. Download `speethon-0.1.0.vsix`
2. VS Code → `Ctrl+Shift+P` → **Extensions: Install from VSIX...**
3. Select the file

After that, `.sp` files get Speethon syntax highlighting.

> **Note:** The first official release is created when you push a tag (see below). Until then, use the source version.

---

## Create the release (generate .exe + .vsix)

In the repo, run (GitHub Actions builds everything):

```bash
git tag v0.1.0
git push origin v0.1.0
```

Then open **Actions** on GitHub, wait for the build, and the files appear under **Releases**.

---

## Use from source (without .exe)

```bash
git clone https://github.com/Nexus-Products-ofc/speethon.git
cd speethon
python src/main.py Example.sp
```

Or:

```bash
./bin/speethon Example.sp
```

---

## Write code like Python

```python
print("Hello from Speethon!")

def add(a, b):
    return a + b

print(add(10, 20))
```

Save as `hello.sp` and run with `speethon.exe hello.sp`.

---

## Docs

- [Installation](docs/installation.md)
- [Language Guide](docs/language.md)
- [Benchmarks](docs/benchmarks.md)
- [Roadmap](docs/roadmap.md)

---

## Status (v0.1.0)

Working prototype: variables, math, `if`/`else`, `while`, functions, recursion.

Coming later: lists, `for`, classes, real JIT speed.

---

## License

MIT
