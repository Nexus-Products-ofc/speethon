#!/usr/bin/env python3
"""Testes básicos do Speethon"""

import sys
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
    
    # Captura output do print
    outputs = []
    
    def capture_print(*args):
        outputs.append(" ".join(str(a) for a in args))
    
    interp.globals.define("print", capture_print)
    interp.interpret(stmts)
    return outputs


def test_hello():
    out = run_speethon('print("hello")')
    assert out == ["hello"], f"Esperado ['hello'], got {out}"
    print("✓ test_hello")


def test_arithmetic():
    out = run_speethon("""
a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
""")
    assert out == ["13", "7", "30", "3.3333333333333335"], f"Got {out}"
    print("✓ test_arithmetic")


def test_if():
    out = run_speethon("""
x = 10
if x > 5:
    print("maior")
else:
    print("menor")
""")
    assert out == ["maior"], f"Got {out}"
    print("✓ test_if")


def test_while():
    out = run_speethon("""
i = 0
soma = 0
while i < 5:
    soma = soma + i
    i = i + 1
print(soma)
""")
    assert out == ["10"], f"Got {out}"
    print("✓ test_while")


def test_function():
    out = run_speethon("""
def dobra(x):
    return x * 2

print(dobra(21))
""")
    assert out == ["42"], f"Got {out}"
    print("✓ test_function")


def test_recursive():
    out = run_speethon("""
def fat(n):
    if n <= 1:
        return 1
    return n * fat(n - 1)

print(fat(5))
""")
    assert out == ["120"], f"Got {out}"
    print("✓ test_recursive")


if __name__ == "__main__":
    test_hello()
    test_arithmetic()
    test_if()
    test_while()
    test_function()
    test_recursive()
    print("\n✅ Todos os testes passaram!")
