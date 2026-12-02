# How to publish Speethon (.exe + VS Code extension)

## Automatic build (recommended)

1. Open the repository on GitHub
2. Go to **Actions**
3. Select **Build and Release**
4. Click **Run workflow** (workflow_dispatch)
   - Or create a tag:
     ```bash
     git tag v0.1.0
     git push origin v0.1.0
     ```
5. Wait for the job to finish
6. Open **Releases** — you will see:
   - `speethon.exe` (Windows)
   - `speethon` (Linux)
   - `speethon-0.1.0.vsix` (VS Code extension)

Users only need to download these files.

---

## Install the VS Code extension (users)

1. Download the `.vsix` from Releases
2. VS Code → `Ctrl+Shift+P`
3. **Extensions: Install from VSIX...**
4. Select the file

---

## Publish to VS Code Marketplace (optional)

To appear in the official marketplace search:

1. Create a publisher at https://marketplace.visualstudio.com/manage
2. Get a Personal Access Token (Azure DevOps) with Marketplace scope
3. On your machine:

```bash
npm install -g @vscode/vsce
cd vscode-extension
vsce login nexus-products
vsce publish
```

Until that is done, the `.vsix` from GitHub Releases works perfectly for manual install.

---

## Local build (optional)

### Windows .exe

```bash
pip install pyinstaller
pyinstaller --onefile --name speethon --console src/main.py
# Output: dist/speethon.exe
```

### VS Code .vsix

```bash
npm install -g @vscode/vsce
cd vscode-extension
vsce package
# Output: speethon-0.1.0.vsix
```
