#!/usr/bin/env python3
import sys
from interpreter import run

def run_mur_file(filename):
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
    if len(sys.argv) < 2:
        print("Usage: python3 mur.py <file.mur>")
        sys.exit(1)
    
    run_mur_file(sys.argv[1])
