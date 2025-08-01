@echo off
title Herramienta de Limpieza de Excel CFE
echo.
echo  ==============================================================
echo  ^^                                                          ^^
echo  ^^         HERRAMIENTA DE LIMPIEZA DE EXCEL - CFE           ^^
echo  ^^                                                          ^^
echo  ==============================================================
echo.
echo  Iniciando aplicacion...
echo.

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Activar entorno virtual
call excel_cleaner_env\Scripts\activate.bat

REM Ejecutar aplicacion
echo  Abriendo Herramienta de Limpieza de Excel CFE
echo.
echo  INSTRUCCIONES RAPIDAS:
echo  ========================
echo  1. Clic en "Examinar..." - Seleccionar archivo .xls
echo  2. Clic en "Procesar Archivo" (boton verde)
echo  3. Esperar a que termine el procesamiento
echo  4. El archivo limpio (.xlsx) se guardara automaticamente
echo.
echo  Presiona CUALQUIER TECLA para continuar...
pause >nul

python main.py

echo.
echo  Aplicacion finalizada.
echo  Revisa la carpeta para encontrar tu archivo procesado.
echo.
pause 