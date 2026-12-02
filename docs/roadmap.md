# Roadmap

## Vision

Build a language that feels exactly like Python but can reach near-native performance through:

1. A clean front-end (lexer + parser) — **done**
2. A custom bytecode format + efficient VM
3. An aggressive JIT compiler (inspired by Java HotSpot and PyPy)

---

## Phases

### Phase 0 — Prototype (current)
- [x] Lexer with indentation support
- [x] Parser (recursive descent)
- [x] Tree-walk interpreter
- [x] Basic control flow and functions
- [x] Simple tests and examples

### Phase 1 — Language completeness
- [ ] Lists, dictionaries, tuples
- [ ] `for` loops and iteration protocol
- [ ] Classes and basic OOP
- [ ] Modules and `import`
- [ ] Exception handling
- [ ] Better error messages

### Phase 2 — Bytecode VM
- [ ] Design Speethon bytecode
- [ ] Compiler from AST → bytecode
- [ ] Stack-based or register-based VM (C or Rust)
- [ ] Replace tree-walk interpreter

### Phase 3 — JIT
- [ ] Profiling of hot functions/loops
- [ ] Intermediate representation (IR)
- [ ] Code generation to native (or use interop with existing JIT libraries)
- [ ] Optimizations: type specialization, inlining, etc.

### Phase 4 — Ecosystem
- [ ] Package manager / simple modules
- [ ] Interoperability with Python libraries (FFI / embedding)
- [ ] Standard library
- [ ] Better tooling (formatter, linter, language server)

---

## Success Metrics

- Syntax remains as close as possible to Python 3
- On numerical / loop-heavy code, reach competitive performance with PyPy and approach C speeds on hot paths
- Keep the language simple and fun to use
