@echo off
chcp 65001 > nul
title Antigravity Skills Sync & Publish

cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0publish.ps1" %*

echo.
echo ========================================================
echo 処理が完了しました。何かキーを押すとウィンドウを閉じます。
pause > nul
