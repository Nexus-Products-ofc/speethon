# Speethon 🚀

**Speed + Python**

> Python igualzinho... mas **muito mais rápido**.

Speethon é uma linguagem de programação com **sintaxe idêntica ao Python**, mas projetada desde o início para ser extremamente rápida usando as mesmas técnicas do Java (bytecode + JIT compilation).

## Status atual (v0.1.0)

✅ **Protótipo funcional** com:

- Lexer completo
- Parser (recursive descent)
- Interpreter com suporte a:
  - Variáveis e atribuição
  - Aritmética e comparações
  - `if` / `elif` / `else`
  - `while`
  - Funções (incluindo recursão)
  - `print`, `return`
  - Builtins básicos (`range`, `len`, `int`, etc.)

## Como rodar

```bash
# Entrar na pasta do projeto
cd speethon

# Rodar um arquivo .sp
python3 src/main.py examples/hello.sp
python3 src/main.py examples/fibo.sp
python3 src/main.py examples/loop.sp

# Ou entrar no REPL
python3 src/main.py
```

## Exemplos

### Hello World
```python
print("Olá, mundo!")
print("Bem-vindo ao Speethon 🚀")
```

### Fibonacci
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(10))  # 55
```

### Loop
```python
soma = 0
i = 1
while i <= 100:
    soma = soma + i
    i = i + 1
print(soma)  # 5050
```

## Roadmap

- [x] Lexer
- [x] Parser básico
- [x] Interpreter
- [x] Funções e recursão
- [ ] Suporte a listas e dicionários
- [ ] `for` loops
- [ ] Classes / OOP básico
- [ ] Compilação para bytecode próprio
- [ ] **JIT compilation** (o grande objetivo - estilo HotSpot do Java)
- [ ] Integração com bibliotecas Python (FFI)

## A visão de longo prazo

O interpretador atual é um protótipo em Python (meta!). O plano real é:

1. Compilar Speethon → Bytecode próprio
2. Executar o bytecode em uma VM eficiente (escrita em C/Rust)
3. Adicionar um **JIT agressivo** que transforma trechos "quentes" em código de máquina nativo
4. Resultado: velocidade próxima de C, com a produtividade do Python

É exatamente o que o Java faz com o HotSpot, e o que o PyPy tenta fazer com o Python.

## Testes

```bash
python3 tests/test_basic.py
```

## Licença

MIT
