@echo off
cd /d "%~dp0"
call "%USERPROFILE%\miniconda3\Scripts\activate.bat" jaicum
python jaicum_bridge.py --project .
pause