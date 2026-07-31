@echo off
setlocal
cd /d "%~dp0.."

echo ============================================
echo  Focus To-Do - Builder
echo ============================================
echo.

:: Odczytaj wersje z version.txt
set /p VERSION=<version.txt
echo Wersja: %VERSION%
echo.

:: Aktywuj venv
call venv\Scripts\activate.bat

:: === KROK 1: PyInstaller ===
echo [1/2] Budowanie EXE (PyInstaller)...
pyinstaller build\FocusToDo.spec --clean --noconfirm --distpath dist --workpath build\work

if errorlevel 1 (
    echo.
    echo BLAD: PyInstaller nie powiodl sie!
    pause
    exit /b 1
)
echo    OK - dist\FocusToDo\FocusToDo.exe
echo.

:: === KROK 2: Inno Setup ===
echo [2/2] Tworzenie instalatora (Inno Setup)...

set ISCC=""
if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" set ISCC="C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
if exist "C:\Program Files\Inno Setup 6\ISCC.exe"       set ISCC="C:\Program Files\Inno Setup 6\ISCC.exe"

if %ISCC%=="" (
    echo.
    echo BLAD: Nie znaleziono Inno Setup 6!
    echo Pobierz z: https://jrsoftware.org/isdl.php
    pause
    exit /b 1
)

%ISCC% /DMyAppVersion=%VERSION% build\installer.iss

if errorlevel 1 (
    echo.
    echo BLAD: Inno Setup nie powiodl sie!
    pause
    exit /b 1
)

echo.
echo ============================================
echo  GOTOWE!
echo  Instalator: dist\FocusToDo_Setup_%VERSION%.exe
echo ============================================
pause
