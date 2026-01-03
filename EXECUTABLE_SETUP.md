# Murtaza Executable Setup Guide

## Option 1: Using Batch File (Easiest for Windows)

The `murtaza.bat` file is ready to use immediately:

```bash
murtaza.bat hello.mur
```

Or simply:
```bash
murtaza hello.mur
```

## Option 2: Using PowerShell

```powershell
.\murtaza.ps1 hello.mur
```

## Option 3: Create Standalone EXE (Requires PyInstaller)

If you want a true `.exe` file:

1. Install PyInstaller:
```bash
pip install pyinstaller
```

2. Run the setup script:
```bash
python setup_exe.py
```

3. The executable will be created in `dist/murtaza.exe`

4. Add to PATH (optional):
```bash
set PATH=%PATH%;C:\path\to\pro\dist
```

Then use globally:
```bash
murtaza hello.mur
```

## Quick Test

Create a file `hello.mur`:
```
likho bhai greeting = "Namaste";
dikhao bhai greeting;
```

Run it:
```bash
murtaza hello.mur
```

Output:
```
Namaste
```

## File Descriptions

- `murtaza.bat` - Windows batch file (ready to use)
- `murtaza.ps1` - PowerShell script (ready to use)
- `murtaza_main.py` - Main Python entry point
- `setup_exe.py` - Script to create standalone EXE

## Troubleshooting

**"python3 not found"**
- Make sure Python 3 is installed and in PATH
- Try using `python` instead of `python3`

**"File not found"**
- Make sure the `.mur` file exists in the current directory
- Use full path: `murtaza C:\path\to\file.mur`

**Want to modify the executable name?**
- Edit `murtaza.bat` or `murtaza.ps1`
- Change the script name in `setup_exe.py`
