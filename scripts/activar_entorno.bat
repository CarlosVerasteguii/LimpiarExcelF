@echo off
echo.
echo ================================================================
echo    HERRAMIENTA DE LIMPIEZA DE EXCEL CFE - ACTIVACION AUTOMATICA
echo ================================================================
echo.
echo [1/3] Activando entorno virtual...
call excel_cleaner_env\Scripts\activate.bat
echo.
echo [2/3] Verificando instalacion...
python --version
echo.
echo [3/3] Entorno listo. Ejecutando aplicacion...
echo.
echo ================================================================
echo    INSTRUCCIONES DE USO:
echo ================================================================
echo 1. Se abrira la ventana de la aplicacion CFE
echo 2. Haz clic en "Examinar..." para seleccionar tu archivo .xls
echo 3. Haz clic en "Procesar Archivo" (boton verde)
echo 4. El archivo limpio se guardara automaticamente como .xlsx
echo ================================================================
echo.
pause
python main.py
pause 