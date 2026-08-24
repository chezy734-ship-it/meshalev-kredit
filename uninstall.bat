@echo off
chcp 65001 >nul 2>&1
title AudioCraft Pro - Uninstall
echo ============================================
echo   AudioCraft Pro - Uninstall
echo ============================================
echo.

if exist "%USERPROFILE%\Desktop\AudioCraftPro.lnk" (
    del "%USERPROFILE%\Desktop\AudioCraftPro.lnk" 2>nul
    echo [OK] Desktop shortcut removed
)
if exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\AudioCraftPro.lnk" (
    del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\AudioCraftPro.lnk" 2>nul
    echo [OK] Start Menu shortcut removed
)

:: Stop running process
taskkill /IM "AudioCraftPro.exe" /F >nul 2>&1
taskkill /IM "audio_craft_pro.py" /F >nul 2>&1

echo.
echo To fully remove, delete this folder manually:
echo   %~dp0
echo.
pause
