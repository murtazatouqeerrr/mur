@echo off
REM Murtaza - .MUR Language Compiler
REM This batch file runs the .MUR interpreter

setlocal enabledelayedexpansion

if "%1"=="" (
    echo Murtaza - .MUR Language Compiler
    echo Usage: murtaza ^<file.mur^>
    echo.
    echo Example:
    echo   murtaza hello.mur
    exit /b 1
)

REM Get the directory where this batch file is located
set SCRIPT_DIR=%~dp0

REM Run the Python interpreter
python "%SCRIPT_DIR%murtaza_main.py" %*
