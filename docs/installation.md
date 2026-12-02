# Installation Guide

Speethon is designed to feel like Python: one command + VS Code recognizes the language + Run button.

---

## 1. Download

1. Go to: https://github.com/Nexus-Products-ofc/speethon
2. Click **Code → Download ZIP**
3. Extract the folder

---

## 2. Open in VS Code

1. Open **VS Code**
2. **File → Open Folder** → select the `speethon` folder

---

## 3. Run button in VS Code (important)

Para o botão **Run** funcionar, instale a extensão **Code Runner**:

1. No VS Code, vá em **Extensions** (`Ctrl+Shift+X`)
2. Procure por **Code Runner** (autor: Jun Han)
3. Clique em **Install**

Depois disso:

1. Abra um arquivo `.sp` (ex: `Example.sp`)
2. Clique no botão ▶ **Run** (canto superior direito)
   ou pressione `Ctrl+Alt+N`

O arquivo vai rodar automaticamente.

> O projeto já vem com a configuração em `.vscode/settings.json` para o Code Runner saber como executar arquivos `.sp`.

### Alternativa sem Code Runner

1. Abra o arquivo `.sp`
2. Vá em **Run and Debug** (ícone de play com bug)
3. Escolha **Run Speethon File**
4. Aperte F5

---

## 4. Reconhecer a linguagem Speethon

### Opção A — Extensão do projeto

1. `Ctrl+Shift+P`
2. Digite: **Extensions: Install from Location...**
3. Selecione a pasta `vscode-extension`

### Opção B — Rápida

1. Abra um arquivo `.sp`
2. Clique no idioma no canto inferior direito
3. Escolha **Python**

---

## 5. Comando no terminal

```bash
# Linux / macOS
./bin/speethon Example.sp

# Windows
bin\speethon.bat Example.sp

# Ou sempre funciona:
python src/main.py Example.sp
```

---

## Resumo

| O que você quer              | Como fazer                                      |
|-----------------------------|-------------------------------------------------|
| Botão Run no VS Code        | Instalar extensão **Code Runner**               |
| VS Code reconhecer `.sp`    | Instalar pasta `vscode-extension`               |
| Rodar pelo terminal         | `python src/main.py arquivo.sp`                 |
| Escrever código             | Exatamente como Python                          |

---

Dúvida?  
https://github.com/Nexus-Products-ofc/speethon/discussions
