#!/usr/bin/env python3
"""
Speethon - A linguagem Python 100x mais rápida (protótipo)

Uso:
    python main.py                  # REPL
    python main.py arquivo.sp       # Executa arquivo
    python main.py -i               # REPL explícito
"""

import sys
import time
from pathlib import Path

# Adiciona o diretório atual ao path
sys.path.insert(0, str(Path(__file__).parent))

from lexer import Lexer
from parser import Parser
from interpreter import Interpreter


def run(source: str, filename: str = "<stdin>"):
    try:
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        
        parser = Parser(tokens)
        statements = parser.parse()
        
        interpreter = Interpreter()
        interpreter.interpret(statements)
    except SyntaxError as e:
        print(f"[Speethon] Erro de sintaxe: {e}")
    except Exception as e:
        print(f"[Speethon] Erro: {e}")


def run_file(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"[Speethon] Arquivo não encontrado: {path}")
        return
    
    start = time.perf_counter()
    run(source, filename=path)
    end = time.perf_counter()
    print(f"\n[Speethon] Tempo de execução: {end - start:.6f}s")


def run_repl():
    print("=" * 50)
    print("  Speethon 0.1.0 - Python com velocidade de foguete")
    print("  Digite 'exit' para sair")
    print("=" * 50)
    
    interpreter = Interpreter()
    
    while True:
        try:
            line = input("\nspeethon> ")
            if line.strip().lower() in ("exit", "quit", "sair"):
                print("Até mais! 🚀")
                break
            if not line.strip():
                continue
            
            # Para o REPL usamos uma nova sessão simples
            run(line)
        except EOFError:
            print("\nAté mais! 🚀")
            break
        except KeyboardInterrupt:
            print("\n(use 'exit' para sair)")


def main():
    if len(sys.argv) == 1:
        run_repl()
    elif sys.argv[1] in ("-i", "--repl", "-"):
        run_repl()
    else:
        run_file(sys.argv[1])


if __name__ == "__main__":
    main()
