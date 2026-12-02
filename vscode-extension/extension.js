const vscode = require("vscode");
const { exec } = require("child_process");
const path = require("path");
const fs = require("fs");

function findSpeethonCommand(workspaceRoot) {
  if (!workspaceRoot) return null;

  const candidates = [
    path.join(workspaceRoot, "speethon.exe"),
    path.join(workspaceRoot, "dist", "speethon.exe"),
    path.join(workspaceRoot, "bin", "speethon.bat"),
    path.join(workspaceRoot, "bin", "speethon"),
    path.join(workspaceRoot, "src", "main.py"),
  ];

  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  return null;
}

function buildCommand(file, workspaceRoot) {
  const found = findSpeethonCommand(workspaceRoot);

  if (found && found.endsWith("main.py")) {
    return `python "${found}" "${file}"`;
  }
  if (found && (found.endsWith("speethon.exe") || found.endsWith("speethon.bat") || found.endsWith(`${path.sep}speethon`))) {
    return `"${found}" "${file}"`;
  }

  // Fallback: hope speethon is on PATH, else python -m style via main if possible
  return `speethon "${file}"`;
}

function activate(context) {
  const runFile = vscode.commands.registerCommand("speethon.runFile", () => {
    const editor = vscode.window.activeTextEditor;
    if (!editor) {
      vscode.window.showErrorMessage("No active file to run.");
      return;
    }

    const file = editor.document.fileName;
    if (!file.endsWith(".sp")) {
      vscode.window.showErrorMessage("Open a .sp file to run with Speethon.");
      return;
    }

    // Save first (like typical Run behavior)
    editor.document.save().then(() => {
      const folders = vscode.workspace.workspaceFolders;
      const root = folders && folders.length ? folders[0].uri.fsPath : path.dirname(file);
      const cmd = buildCommand(file, root);

      const terminal = vscode.window.createTerminal("Speethon");
      terminal.show();
      terminal.sendText(cmd);
    });
  });

  context.subscriptions.push(runFile);
}

function deactivate() {}

module.exports = { activate, deactivate };
