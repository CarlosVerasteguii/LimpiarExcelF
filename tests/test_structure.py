#!/usr/bin/env python3
"""
Script de prueba para verificar la estructura del proyecto.
Ejecuta validaciones básicas sin procesar archivos reales.
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Prueba que todas las importaciones funcionen correctamente."""
    print("Probando importaciones...")
    
    try:
        import constants
        print("✓ constants.py importado correctamente")
        
        # Verificar constantes críticas
        assert hasattr(constants, 'CODIFICACION')
        assert hasattr(constants, 'LINEAS_A_IGNORAR_AL_INICIO')
        assert hasattr(constants, 'NOMBRES_COLUMNAS_ESPERADOS')
        assert len(constants.NOMBRES_COLUMNAS_ESPERADOS) == 12
        print("✓ Constantes validadas")
        
    except Exception as e:
        print(f"✗ Error en constants.py: {e}")
        return False
    
    try:
        from excel_processor import ExcelProcessor
        processor = ExcelProcessor()
        print("✓ ExcelProcessor importado y instanciado")
        
        # Verificar métodos críticos
        assert hasattr(processor, 'process_excel_file')
        assert hasattr(processor, 'process_excel_file_worker')
        print("✓ Métodos de ExcelProcessor validados")
        
    except Exception as e:
        print(f"✗ Error en excel_processor.py: {e}")
        return False
    
    try:
        # Solo probar importación de GUI si PyQt6 está disponible
        try:
            from PyQt6.QtWidgets import QApplication
            from gui_main_window import ExcelCleanerMainWindow
            print("✓ GUI principal importada correctamente")
        except ImportError:
            print("⚠ PyQt6 no disponible, saltando prueba de GUI")
        
    except Exception as e:
        print(f"✗ Error en gui_main_window.py: {e}")
        return False
    
    return True

def test_file_structure():
    """Verifica que todos los archivos necesarios estén presentes."""
    print("\nVerificando estructura de archivos...")
    
    required_files = [
        "main.py",
        "constants.py", 
        "excel_processor.py",
        "gui_main_window.py",
        "requirements.txt",
        "README.md",
        "__init__.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
        else:
            print(f"✓ {file}")
    
    if missing_files:
        print(f"✗ Archivos faltantes: {missing_files}")
        return False
    
    return True

def test_processor_functionality():
    """Prueba básica de funcionalidad del procesador."""
    print("\nProbando funcionalidad básica del procesador...")
    
    try:
        from excel_processor import ExcelProcessor
        processor = ExcelProcessor()
        
        # Probar validación de archivo (con archivo inexistente)
        result = processor._validate_input_file("archivo_inexistente.xlsx")
        assert result == False
        print("✓ Validación de archivo inexistente funciona")
        
        # Probar generación de ruta de salida
        output_path = processor._generate_output_path("test_file.xls")
        assert output_path.endswith("_limpio.xlsx")
        print("✓ Generación de ruta de salida funciona")
        
        return True
        
    except Exception as e:
        print(f"✗ Error en pruebas del procesador: {e}")
        return False

def main():
    """Función principal de pruebas."""
    print("=" * 60)
    print("    PRUEBAS DE ESTRUCTURA DEL PROYECTO")
    print("=" * 60)
    
    all_tests_passed = True
    
    # Ejecutar pruebas
    all_tests_passed &= test_file_structure()
    all_tests_passed &= test_imports()
    all_tests_passed &= test_processor_functionality()
    
    print("\n" + "=" * 60)
    if all_tests_passed:
        print("✓ TODAS LAS PRUEBAS PASARON")
        print("El proyecto está correctamente estructurado y listo para desarrollo.")
        print("\nPróximos pasos:")
        print("1. Instalar dependencias: pip install -r requirements.txt")
        print("2. Ejecutar aplicación: python main.py")
        print("3. Implementar lógica de procesamiento en excel_processor.py")
    else:
        print("✗ ALGUNAS PRUEBAS FALLARON")
        print("Revise los errores anteriores y corrija los problemas.")
        sys.exit(1)

if __name__ == "__main__":
    main() 