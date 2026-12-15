@echo off
REM Menjalankan seluruh simulasi dan uji V&V (Windows). Klik dua kali file ini.
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python belum terpasang atau belum masuk PATH. Pasang dari python.org dan centang "Add python.exe to PATH".
  pause
  exit /b 1
)
echo [1/3] Memasang paket...
python -m pip install -r requirements.txt
echo [2/3] Menjalankan eksperimen semua skenario...
python src\experiment.py
echo [3/3] Menjalankan uji V^&V...
python src\vv_tests.py
echo.
echo Selesai. Lihat hasil di folder results.
pause
