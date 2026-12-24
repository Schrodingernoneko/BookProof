@echo off
setlocal
cd /d "%~dp0"
where uv >nul 2>&1 || (echo Please install uv first. & pause & exit /b 1)
if not exist ".venv\Scripts\python.exe" (
    uv venv --python 3.12 .venv
    if errorlevel 1 goto fail
)
uv pip install --python .venv\Scripts\python.exe -r pyproject.toml
if errorlevel 1 goto fail
if not exist ".build" mkdir ".build"
"%WINDIR%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /platform:x64 /out:.build\NdlHost.exe NdlHost.cs
if errorlevel 1 goto fail
.venv\Scripts\python.exe -B setup_ndl.py
if errorlevel 1 goto fail
if "%~1"=="--install" exit /b 0
.venv\Scripts\python.exe -B bookproof.py
if errorlevel 1 goto fail
exit /b 0
:fail
pause
exit /b 1

