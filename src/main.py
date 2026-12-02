#!/usr/bin/env python3
"""
Speethon - Python with rocket speed (prototype)

Usage:
    python main.py                  # REPL
    python main.py file.sp          # Run a file
    python main.py -i               # Explicit REPL
"""

import sys
import time
from pathlib import Path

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
        print(f"[Speethon] Syntax error: {e}")
    except Exception as e:
        print(f"[Speethon] Error: {e}")


def run_file(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"[Speethon] File not found: {path}")
        return

    start = time.perf_counter()
    run(source, filename=path)
    end = time.perf_counter()
    print(f"\n[Speethon] Execution time: {end - start:.6f}s")


def run_repl():
    print("=" * 50)
    print("  Speethon 0.1.0 - Python with rocket speed")
    print("  Type 'exit' or 'quit' to leave")
    print("=" * 50)

    while True:
        try:
            line = input("\nspeethon> ")
            if line.strip().lower() in ("exit", "quit"):
                print("Goodbye! 🚀")
                break
            if not line.strip():
                continue

            run(line)
        except EOFError:
            print("\nGoodbye! 🚀")
            break
        except KeyboardInterrupt:
            print("\n(use 'exit' to quit)")


def main():
    if len(sys.argv) == 1:
        run_repl()
    elif sys.argv[1] in ("-i", "--repl", "-"):
        run_repl()
    else:
        run_file(sys.argv[1])


if __name__ == "__main__":
    main()
