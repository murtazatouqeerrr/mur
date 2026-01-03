# Murtaza Installation & Usage Guide

## What is Murtaza?

Murtaza is a compiled executable for the `.MUR` programming language. No need to run `python mur.py` anymore - just use `murtaza` directly!

## Installation

### Windows Users

You have 3 options:

#### Option 1: Batch File (Recommended - No Setup Needed)
The `murtaza.bat` file is ready to use immediately!

1. Open Command Prompt
2. Navigate to the project directory:
```bash
cd C:\Users\lenovo\OneDrive\Desktop\pro
```

3. Run your `.mur` files:
```bash
murtaza hello.mur
```

#### Option 2: Add to System PATH (Global Access)

1. Copy the project folder path
2. Open Environment Variables:
   - Press `Win + X` → System
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "User variables", click "New"
   - Variable name: `MURTAZA_PATH`
   - Variable value: `C:\Users\lenovo\OneDrive\Desktop\pro`

3. Edit the `Path` variable and add: `%MURTAZA_PATH%`

4. Restart Command Prompt and use from anywhere:
```bash
murtaza C:\path\to\file.mur
```

#### Option 3: Create Standalone EXE (Advanced)

If you want a true `.exe` file:

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Run the setup script:
```bash
python setup_exe.py
```

3. The executable will be in `dist/murtaza.exe`

4. Add `dist` folder to PATH for global access

### Linux/Mac Users

Use the Python script directly:
```bash
python murtaza_main.py hello.mur
```

Or create an alias:
```bash
alias murtaza='python /path/to/murtaza_main.py'
```

## Quick Start

### 1. Create a `.mur` file

Create `hello.mur`:
```
likho bhai name = "Murtaza";
dikhao bhai "Hello, " + name;
```

### 2. Run it

```bash
murtaza hello.mur
```

Output:
```
Hello, Murtaza
```

## Usage Examples

### Simple Variables
```bash
murtaza variables.mur
```

### Arrays and Objects
```bash
murtaza arrays.mur
```

### Functions
```bash
murtaza functions.mur
```

### Control Flow
```bash
murtaza loops.mur
```

## File Structure

```
pro/
├── murtaza.bat              # Windows batch file (USE THIS)
├── murtaza.ps1              # PowerShell script
├── murtaza_main.py          # Main entry point
├── setup_exe.py             # Create standalone EXE
├── lexer.py                 # Tokenizer
├── parser.py                # Parser
├── interpreter.py           # Interpreter
├── README.md                # Language documentation
├── EXECUTABLE_SETUP.md      # Detailed setup guide
└── test.mur                 # Test file
```

## Troubleshooting

### "murtaza is not recognized"
- Make sure you're in the correct directory
- Or add the folder to PATH
- Or use full path: `C:\path\to\murtaza.bat hello.mur`

### "python not found"
- Install Python 3 from python.org
- Make sure to check "Add Python to PATH" during installation
- Restart Command Prompt after installation

### "File not found"
- Make sure the `.mur` file exists
- Use full path if file is in different directory
- Example: `murtaza C:\Users\lenovo\Desktop\hello.mur`

### Script execution disabled (PowerShell)
If using `murtaza.ps1`, you might get an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Creating Your First Program

1. Create `myprogram.mur`:
```
// Variables
likho bhai greeting = "Welcome to Murtaza";
digit bhai age = 25;

// Print
dikhao bhai greeting;
dikhao bhai age;

// Arrays
likho bhai numbers = [1, 2, 3, 4, 5];
dikhao bhai numbers;

// Functions
kaam add(a, b) {
    wapas a + b;
}

dikhao bhai add(10, 20);
```

2. Run it:
```bash
murtaza myprogram.mur
```

## Next Steps

- Read `README.md` for complete language documentation
- Check `test.mur` and `test_advanced.mur` for examples
- Create your own `.mur` programs!

## Support

For issues or questions:
1. Check the README.md for language features
2. Review test files for examples
3. Ensure Python 3 is properly installed

---

**Happy Coding with Murtaza! 🚀**
