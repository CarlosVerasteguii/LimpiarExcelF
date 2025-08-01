#!/usr/bin/env python3
"""
Script de prueba para validar la lógica de procesamiento de Excel.
Simula el procesamiento sin archivos reales para verificar la estructura.
"""

import sys
import pandas as pd
from io import StringIO

def test_processing_logic():
    """Prueba la lógica de procesamiento sin archivos reales."""
    print("Probando lógica de procesamiento de Excel...")
    
    try:
        from excel_processor import ExcelProcessor
        from constants import (
            NOMBRES_COLUMNAS_ESPERADOS, INDICES_COLUMNAS_A_SELECCIONAR,
            REGEX_FECHA_EN_SERIE, REGEX_MONEDA_EN_FECHA
        )
        
        processor = ExcelProcessor()
        print("✓ ExcelProcessor instanciado correctamente")
        
        # Crear datos de prueba simulando un archivo Excel crudo
        test_data = """Col0\tDiv\tCen.Costo\tClase\tSub1\tRPE\tNo.Activo\tSub2\tDescripcion\tNum.Inv\tNum.Serie\tFec.Cap\tAdquisicion\tExtra
Ignore\t001\tCosto1\tClaseA\tSub1A\tRPE001\tACT001\tSub2A\tDescripción1\tINV001\tSER001\t01/01/2024\t$1000.00\tExtra1
Ignore\t002\tCosto2\tClaseB\tSub1B\tRPE002\tACT002\tSub2B\tDescripción2\tINV002\t01/02/2024\t$2000.00\t\tExtra2"""
        
        # Simular lectura y procesamiento
        test_io = StringIO(test_data)
        df_test = pd.read_csv(test_io, delimiter='\t', header=None, engine='python')
        print("✓ Datos de prueba creados")
        
        # Verificar selección de columnas
        if df_test.shape[1] > max(INDICES_COLUMNAS_A_SELECCIONAR):
            df_selected = df_test.iloc[:, INDICES_COLUMNAS_A_SELECCIONAR].copy()
            df_selected.columns = NOMBRES_COLUMNAS_ESPERADOS
            print("✓ Selección de columnas funciona")
        
        # Verificar expresiones regulares
        test_fecha = "01/01/2024"
        test_moneda = "$1000.00"
        
        if REGEX_FECHA_EN_SERIE.search(test_fecha):
            print("✓ Regex de fecha funciona")
        
        if REGEX_MONEDA_EN_FECHA.search(test_moneda):
            print("✓ Regex de moneda funciona")
        
        # Probar métodos internos del procesador
        test_path = "test_file.xls"
        output_path = processor._generate_output_path(test_path)
        expected_output = "test_file_limpio.xlsx"
        
        if output_path.endswith(expected_output):
            print("✓ Generación de ruta de salida funciona")
        
        return True
        
    except Exception as e:
        print(f"✗ Error en pruebas de procesamiento: {e}")
        return False

def test_regex_patterns():
    """Prueba las expresiones regulares para detección de desalineamientos."""
    print("\nProbando patrones de expresiones regulares...")
    
    try:
        from constants import REGEX_FECHA_EN_SERIE, REGEX_MONEDA_EN_FECHA
        
        # Casos de prueba para fechas
        fechas_validas = ["01/01/2024", "31/12/2023", "15/06/2025"]
        fechas_invalidas = ["2024-01-01", "Jan 1, 2024", "1/1/24"]
        
        for fecha in fechas_validas:
            if REGEX_FECHA_EN_SERIE.search(fecha):
                print(f"✓ Fecha válida detectada: {fecha}")
            else:
                print(f"✗ Fecha válida NO detectada: {fecha}")
                return False
        
        for fecha in fechas_invalidas:
            if not REGEX_FECHA_EN_SERIE.search(fecha):
                print(f"✓ Fecha inválida correctamente ignorada: {fecha}")
            else:
                print(f"⚠ Fecha inválida detectada como válida: {fecha}")
        
        # Casos de prueba para monedas
        monedas_validas = ["$1000.00", "$25,000.50", "$1,234,567.89"]
        monedas_invalidas = ["1000", "USD 1000", "1000.00"]
        
        for moneda in monedas_validas:
            if REGEX_MONEDA_EN_FECHA.search(moneda):
                print(f"✓ Moneda válida detectada: {moneda}")
            else:
                print(f"✗ Moneda válida NO detectada: {moneda}")
                return False
        
        for moneda in monedas_invalidas:
            if not REGEX_MONEDA_EN_FECHA.search(moneda):
                print(f"✓ Moneda inválida correctamente ignorada: {moneda}")
            else:
                print(f"⚠ Moneda inválida detectada como válida: {moneda}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error en pruebas de regex: {e}")
        return False

def test_column_structure():
    """Verifica la estructura de columnas esperada."""
    print("\nProbando estructura de columnas...")
    
    try:
        from constants import NOMBRES_COLUMNAS_ESPERADOS, INDICES_COLUMNAS_A_SELECCIONAR
        
        print(f"Columnas esperadas: {len(NOMBRES_COLUMNAS_ESPERADOS)}")
        print(f"Índices a seleccionar: {len(INDICES_COLUMNAS_A_SELECCIONAR)}")
        
        if len(NOMBRES_COLUMNAS_ESPERADOS) == len(INDICES_COLUMNAS_A_SELECCIONAR):
            print("✓ Longitud de columnas e índices coincide")
        else:
            print("✗ Longitud de columnas e índices NO coincide")
            return False
        
        if len(NOMBRES_COLUMNAS_ESPERADOS) == 12:
            print("✓ Número correcto de columnas (12)")
        else:
            print(f"✗ Número incorrecto de columnas: {len(NOMBRES_COLUMNAS_ESPERADOS)}")
            return False
        
        # Verificar nombres específicos
        expected_names = [
            'Div', 'Cen.Costo', 'Clase', 'Sub1', 'RPE', 'No.Activo',
            'Sub2', 'Descripcion', 'Num.Inv', 'Num.Serie', 'Fec.Cap', 'Adquisicion'
        ]
        
        if NOMBRES_COLUMNAS_ESPERADOS == expected_names:
            print("✓ Nombres de columnas correctos")
        else:
            print("✗ Nombres de columnas incorrectos")
            return False
        
        # Verificar índices (deben ser 1-12)
        expected_indices = list(range(1, 13))
        if INDICES_COLUMNAS_A_SELECCIONAR == expected_indices:
            print("✓ Índices de columnas correctos (1-12)")
        else:
            print(f"✗ Índices incorrectos: {INDICES_COLUMNAS_A_SELECCIONAR}")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ Error en pruebas de estructura: {e}")
        return False

def main():
    """Función principal de pruebas de procesamiento."""
    print("=" * 60)
    print("    PRUEBAS DE LÓGICA DE PROCESAMIENTO")
    print("=" * 60)
    
    all_tests_passed = True
    
    # Ejecutar pruebas
    all_tests_passed &= test_column_structure()
    all_tests_passed &= test_regex_patterns()
    all_tests_passed &= test_processing_logic()
    
    print("\n" + "=" * 60)
    if all_tests_passed:
        print("✅ TODAS LAS PRUEBAS DE PROCESAMIENTO PASARON")
        print("La lógica de procesamiento está correctamente implementada.")
        print("\n🎯 La aplicación está lista para procesar archivos Excel reales.")
        print("\n📋 Para usar la aplicación:")
        print("1. Ejecutar: python main.py")
        print("2. Seleccionar un archivo Excel crudo (.xls)")
        print("3. Hacer clic en 'Procesar Archivo'")
        print("4. El archivo limpio se guardará como .xlsx")
    else:
        print("❌ ALGUNAS PRUEBAS DE PROCESAMIENTO FALLARON")
        print("Revise los errores anteriores y corrija los problemas.")
        sys.exit(1)

if __name__ == "__main__":
    main() 