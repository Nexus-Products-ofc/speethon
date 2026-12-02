@echo off
REM Speethon launcher for Windows
REM Use like: speethon file.sp

set SCRIPT_DIR=%~dp0
set ROOT=%SCRIPT_DIR%..
set SRC=%ROOT%src

python "%SRC%\main.py" %*
