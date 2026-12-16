@echo off
cd /d "%~dp0"
if not exist snapshot.json copy snapshot.example.json snapshot.json >nul
start "" /min pythonw server.py
timeout /t 2 /nobreak >nul
start "" http://127.0.0.1:8766
