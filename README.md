# Speethon 🚀

**Speed + Python**

> Python, but **100x faster**.

Speethon is a programming language designed to be **100% compatible with Python syntax**, while delivering near-native performance by using the same strategy that makes Java fast: high-performance **Just-In-Time (JIT) compilation**.

## The Idea

Traditional Python is interpreted and therefore relatively slow.  
Java, on the other hand, compiles to bytecode and then uses a sophisticated JIT (HotSpot) that turns hot code into native machine code at runtime.

**Speethon does exactly the same:**

1. You write code that is **identical to Python**
2. Speethon compiles it to an intermediate bytecode
3. An aggressive JIT (inspired by Java's HotSpot) transforms frequently executed parts into highly optimized machine code
4. Result: performance close to C/C++/Rust, with Python's productivity

## Goals

- **100% compatible** syntax with Python 3
- Up to **100x faster** performance on compute-intensive code
- Optional typing (like Python) + static typing when you want maximum speed
- Interoperability with existing Python libraries (future)
- Modern runtime with a low-latency garbage collector

## Project Status

🚧 **Concept / Design phase**

This repository is the starting point. Coming soon:

- [ ] Language specification
- [ ] Bytecode design
- [ ] JIT prototype
- [ ] Front-end compiler
- [ ] Runtime

## Why "Speethon"?

**Speed** + **Python** = **Speethon**

Simple, direct, and exactly what we want: Python with the speed it always deserved.

---

Made with ⚡ by people who love Python but suffer from its slowness.
