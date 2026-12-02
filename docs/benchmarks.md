# Benchmarks

## Important Note

The current Speethon implementation is a **tree-walk interpreter written in pure Python**.

This means that **right now Speethon is slower than CPython**, not faster.

The goal of 100x speed comes from the future architecture:

1. Compile Speethon → custom bytecode
2. Execute on a fast VM (C or Rust)
3. Add an aggressive **JIT** (like Java HotSpot) that turns hot code into native machine code

Until the JIT exists, these benchmarks serve as a baseline and correctness check.

---

## How to run the benchmarks

```bash
python3 benchmarks/run_benchmarks.py
```

---

## Current Results (approximate)

Machine: typical modern laptop, Python 3.12

| Benchmark              | Python 3 (CPython) | Speethon 0.1 | Ratio      |
|------------------------|--------------------|--------------|------------|
| Simple loop (1M iters) | ~0.04 s            | ~2.5–4 s     | ~60–100x slower |
| Recursive fib(25)      | ~0.02 s            | ~1.5–2.5 s   | ~80–120x slower |
| Arithmetic heavy       | very fast          | slow         | much slower |

These numbers are expected for a pure-Python tree-walk interpreter.

---

## Future Targets

After bytecode + JIT:

| Goal                        | Target                          |
|-----------------------------|---------------------------------|
| Numeric loops               | Close to C / 10–50x faster than CPython |
| Recursive algorithms        | Competitive with PyPy / Java    |
| Overall (hot code)          | Up to 100x vs CPython on suitable workloads |

---

## Contributing Benchmarks

Feel free to open a PR with new benchmark cases under `benchmarks/`.
