# Murtaza Project Files Guide

## Executable Files (Use These!)

### `murtaza.bat` ⭐ **START HERE (Windows)**
- Windows batch file - ready to use immediately
- No setup required
- Usage: `murtaza hello.mur`

### `murtaza.ps1`
- PowerShell script alternative
- Usage: `.\murtaza.ps1 hello.mur`

### `murtaza_main.py`
- Python entry point for the executable
- Used by both batch and PowerShell scripts
- Can also run directly: `python murtaza_main.py hello.mur`

### `setup_exe.py`
- Creates a standalone `.exe` file using PyInstaller
- Run: `python setup_exe.py`
- Generates: `dist/murtaza.exe`

---

## Language Implementation Files

### `lexer.py`
- Tokenizes `.mur` source code
- Recognizes keywords, operators, literals
- Handles multi-word keywords like "likho bhai", "digit bhai"

### `parser.py`
- Builds Abstract Syntax Tree (AST) from tokens
- Implements operator precedence
- Parses all language constructs

### `interpreter.py`
- Executes the AST
- Manages variable scopes
- Implements built-in functions (sqrt, pow, abs, lambi, jodo, guna)

---

## Documentation Files

### `README.md` 📖 **COMPLETE LANGUAGE DOCUMENTATION**
- Full language reference
- All features explained with examples
- Keywords table
- 4 detailed examples
- Limitations and future enhancements

### `INSTALLATION.md` 🔧 **SETUP GUIDE**
- Step-by-step installation instructions
- 3 different setup options
- Troubleshooting guide
- How to add to PATH

### `EXECUTABLE_SETUP.md`
- Detailed executable creation guide
- PyInstaller instructions
- File descriptions

### `QUICK_START.txt` ⚡ **START HERE**
- Quick reference guide
- Basic usage examples
- Troubleshooting tips

### `FILES_GUIDE.md` (This File)
- Overview of all project files
- What each file does

---

## Test Files

### `test.mur`
- Basic test file
- Tests: variables, arrays, objects, arithmetic, functions
- Run: `murtaza test.mur`

### `test_advanced.mur`
- Advanced features test
- Tests: arrays, objects, string concatenation, math functions, Hindi keywords, loops, switch, try/catch
- Run: `murtaza test_advanced.mur`

### `test.py`
- Python test suite (for development)
- Tests the interpreter directly

---

## Quick Reference

| File | Purpose | Usage |
|------|---------|-------|
| `murtaza.bat` | Main executable | `murtaza hello.mur` |
| `murtaza_main.py` | Python entry point | `python murtaza_main.py hello.mur` |
| `lexer.py` | Tokenizer | (Internal) |
| `parser.py` | Parser | (Internal) |
| `interpreter.py` | Interpreter | (Internal) |
| `README.md` | Language docs | Read for features |
| `INSTALLATION.md` | Setup guide | Read for setup |
| `test.mur` | Basic tests | `murtaza test.mur` |
| `test_advanced.mur` | Advanced tests | `murtaza test_advanced.mur` |

---

## Getting Started

1. **Read**: `QUICK_START.txt` (2 minutes)
2. **Setup**: Follow `INSTALLATION.md` (5 minutes)
3. **Learn**: Read `README.md` (15 minutes)
4. **Test**: Run `murtaza test.mur` (1 minute)
5. **Create**: Write your own `.mur` programs!

---

## File Organization

```
pro/
├── 📄 EXECUTABLE FILES
│   ├── murtaza.bat              ⭐ Use this (Windows)
│   ├── murtaza.ps1              (PowerShell alternative)
│   ├── murtaza_main.py          (Python entry point)
│   └── setup_exe.py             (Create standalone EXE)
│
├── 🔧 LANGUAGE IMPLEMENTATION
│   ├── lexer.py                 (Tokenizer)
│   ├── parser.py                (Parser)
│   └── interpreter.py           (Interpreter)
│
├── 📖 DOCUMENTATION
│   ├── README.md                (Complete reference)
│   ├── INSTALLATION.md          (Setup guide)
│   ├── EXECUTABLE_SETUP.md      (EXE creation)
│   ├── QUICK_START.txt          (Quick reference)
│   └── FILES_GUIDE.md           (This file)
│
└── 🧪 TEST FILES
    ├── test.mur                 (Basic tests)
    ├── test_advanced.mur        (Advanced tests)
    └── test.py                  (Python test suite)
```

---

## Next Steps

1. **Windows Users**: Use `murtaza.bat` immediately
2. **Linux/Mac Users**: Use `python murtaza_main.py`
3. **Want standalone EXE**: Run `python setup_exe.py`
4. **Need help**: Read `README.md` or `INSTALLATION.md`

---

**Happy Coding with Murtaza! 🚀**
