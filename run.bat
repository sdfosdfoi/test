@echo off
echo Starting Cat Facts Script...
echo.
REM Попробуем разные варианты запуска Python
if exist "C:\venv\Scripts\python.exe" (
    C:\venv\Scripts\python.exe cat_facts.py
) else if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python313\python.exe" (
    C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python313\python.exe cat_facts.py
) else (
    python cat_facts.py
)
echo.
echo Script execution completed.
pause
