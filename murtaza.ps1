# Murtaza - .MUR Language Compiler
# PowerShell wrapper for the .MUR interpreter

param(
    [string]$FilePath
)

if ([string]::IsNullOrEmpty($FilePath)) {
    Write-Host "Murtaza - .MUR Language Compiler"
    Write-Host "Usage: .\murtaza.ps1 <file.mur>"
    Write-Host ""
    Write-Host "Example:"
    Write-Host "  .\murtaza.ps1 hello.mur"
    exit 1
}

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$MainScript = Join-Path $ScriptDir "murtaza_main.py"

python $MainScript $FilePath
