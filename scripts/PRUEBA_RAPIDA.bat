@echo off
title Prueba Rapida - Herramienta CFE
echo.
echo ========================================
echo    PRUEBA RAPIDA - HERRAMIENTA CFE
echo ========================================
echo.
echo Activando entorno virtual...
call excel_cleaner_env\Scripts\activate.bat
echo.
echo Ejecutando aplicacion...
python main.py
echo.
echo Prueba completada.
pause 