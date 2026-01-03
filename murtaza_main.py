#!/usr/bin/env python3
"""
Murtaza - .MUR Language Compiler/Interpreter
Main entry point for the executable
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interpreter import run

def main():
    if len(sys.argv) < 2:
        print("Murtaza - .MUR Language Compiler")
        print("Usage: murtaza <file.mur>")
        print("\nExample:")
        print("  murtaza hello.mur")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            code = f.read()
        run(code)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
