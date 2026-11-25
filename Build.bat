@echo off
color 02
setlocal
cd /d "%~dp0"

set "SRC=%~dp0FireworksSS\FireworksSS.py"
set "ICON=%~dp0FireworksSS\Res\Fireworks.ico"
set "OUT=%~dp0bin\Release"
set "WORK=%~dp0build"

rem Use the "py" launcher if present, otherwise "python"
where py >nul 2>nul && (set "PY=py -3") || (set "PY=python")

%PY% -m pip install --upgrade --quiet pyinstaller || goto :error

echo Building...
%PY% -m PyInstaller --noconfirm --clean --onefile --windowed ^
   --name FireworksSS ^
   --icon "%ICON%" ^
   --exclude-module platform_linux ^
   --distpath "%OUT%" ^
   --workpath "%WORK%" ^
   --specpath "%WORK%" ^
   "%SRC%"

ren "%OUT%\FireworksSS.exe" "%OUT%\FireworksSS.scr"
copy /Y "%~dp0*.md" "%OUT%" >nul 2>nul
copy /Y "%~dp0*.txt" "%OUT%" >nul 2>nul

timeout /t 7
