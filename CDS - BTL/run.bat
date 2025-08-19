@echo off
echo ========================================
echo    ExamMix Pro - Hệ thống trộn đề thi
echo ========================================
echo.

echo [1/4] Kiem tra Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python khong duoc cai dat hoac khong co trong PATH
    echo Vui long cai dat Python 3.7+ va thu lai
    pause
    exit /b 1
)
echo OK: Python da duoc cai dat

echo.
echo [2/4] Kiem tra va cai dat thu vien...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Khong the cai dat thu vien
    pause
    exit /b 1
)
echo OK: Thu vien da duoc cai dat

echo.
echo [3/4] Khoi tao du lieu mau...
python init_data.py
if errorlevel 1 (
    echo ERROR: Khong the khoi tao du lieu mau
    pause
    exit /b 1
)
echo OK: Du lieu mau da duoc khoi tao

echo.
echo [4/4] Khoi dong ung dung...
echo.
echo ========================================
echo    ExamMix Pro da san sang!
echo ========================================
echo.
echo 🌐 Truy cap: http://localhost:5000
echo 👤 Admin: username=admin, password=admin123
echo 👨‍🏫 Teacher: username=teacher, password=teacher123
echo.
echo Nhan Ctrl+C de dung ung dung
echo ========================================
echo.

python app.py

pause 