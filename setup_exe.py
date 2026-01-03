#!/usr/bin/env python3
"""
Setup script to create a standalone executable for Murtaza
Run this to generate the murtaza.exe file
"""
import os
import sys
import shutil
import subprocess

def create_executable():
    """Create standalone executable using PyInstaller"""
    try:
        import PyInstaller
    except ImportError:
        print("PyInstaller not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    print("Creating Murtaza executable...")
    
    # Build the executable
    subprocess.check_call([
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--name=murtaza",
        "--icon=NONE",
        "--console",
        "murtaza_main.py"
    ])
    
    print("\n✅ Executable created successfully!")
    print("Location: ./dist/murtaza.exe")
    print("\nUsage:")
    print("  murtaza.exe hello.mur")
    print("\nOr add to PATH for global access:")
    print("  set PATH=%PATH%;C:\\path\\to\\pro\\dist")

if __name__ == "__main__":
    create_executable()
