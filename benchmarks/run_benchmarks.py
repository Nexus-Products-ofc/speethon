#!/usr/bin/env python3
"""
Simple benchmarks for Speethon vs pure Python.
Note: Current Speethon is a tree-walk interpreter → expected to be slower.
"""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from lexer import Lexer
from parser import Parser
from interpreter import Interpreter


def run_speethon(source: str):
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    stmts = parser.parse()
    interp = Interpreter()
    # Silence print for benchmarks
    interp.globals.define("print", lambda *args: None)
    start = time.perf_counter()
    interp.interpret(stmts)
    end = time.perf_counter()
    return end - start


def run_python(func):
    start = time.perf_counter()
    func()
    end = time.perf_counter()
    return end - start


def bench_loop():
    # Speethon version
    source = """
i = 0
while i < 100000:
    i = i + 1
"""
    speethon_time = run_speethon(source)

    # Pure Python
    def py_loop():
        i = 0
        while i < 100000:
            i = i + 1

    python_time = run_python(py_loop)

    print("=== Loop 100k iterations ===")
    print(f"Python 3:  {python_time:.6f} s")
    print(f"Speethon:  {speethon_time:.6f} s")
    print(f"Ratio:     {speethon_time / python_time:.1f}x slower (expected for prototype)\n")


def bench_fib():
    source = """
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

fib(20)
"""
    speethon_time = run_speethon(source)

    def py_fib():
        def fib(n):
            if n <= 1:
                return n
            return fib(n - 1) + fib(n - 2)
        fib(20)

    python_time = run_python(py_fib)

    print("=== Recursive fib(20) ===")
    print(f"Python 3:  {python_time:.6f} s")
    print(f"Speethon:  {speethon_time:.6f} s")
    print(f"Ratio:     {speethon_time / python_time:.1f}x slower (expected for prototype)\n")


if __name__ == "__main__":
    print("Speethon Benchmarks (v0.1.0 - tree-walk prototype)\n")
    bench_loop()
    bench_fib()
    print("Note: Real speed gains will come after bytecode + JIT.")
