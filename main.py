#!/usr/bin/env python3
"""
Herramienta de Limpieza de Excel - CFE
======================================

Aplicación principal para convertir archivos Excel "crudos" en datos estructurados.
Esta herramienta fue separada del "Generador Formatos Mantenimiento TI" para crear
una solución independiente y especializada.

Autor: Equipo de Desarrollo CFE
Versión: 1.0.0
"""

import sys
import os
from pathlib import Path

# Agregar el directorio actual al path para importaciones
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def check_dependencies():
    """
    Verifica que todas las dependencias estén instaladas.
    
    Returns:
        bool: True si todas las dependencias están disponibles
    """
    missing_deps = []
    
    try:
        import pandas
    except ImportError:
        missing_deps.append("pandas")
    
    try:
        import openpyxl
    except ImportError:
        missing_deps.append("openpyxl")
    
    try:
        from PyQt6.QtWidgets import QApplication
    except ImportError:
        missing_deps.append("PyQt6")
    
    if missing_deps:
        print("ERROR: Faltan las siguientes dependencias:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\nPor favor, instálelas ejecutando:")
        print("pip install pandas openpyxl PyQt6")
        print("\nO usando el archivo requirements.txt:")
        print("pip install -r requirements.txt")
        return False
    
    return True


def main():
    """Función principal de la aplicación."""
    print("=" * 60)
    print("    Herramienta de Limpieza de Excel - CFE")
    print("=" * 60)
    print("Verificando dependencias...")
    
    if not check_dependencies():
        sys.exit(1)
    
    print("✓ Todas las dependencias están disponibles")
    print("Iniciando interfaz gráfica...")
    
    try:
        # Importar y ejecutar la GUI
        from gui_main_window import main as gui_main
        gui_main()
        
    except Exception as e:
        print(f"\nERROR: No se pudo iniciar la aplicación: {e}")
        print("\nAsegúrese de que:")
        print("1. Todas las dependencias están instaladas correctamente")
        print("2. Los archivos del proyecto están completos")
        print("3. Tiene permisos para ejecutar la aplicación")
        sys.exit(1)


if __name__ == "__main__":
    main() 