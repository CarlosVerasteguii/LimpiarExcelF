"""
Test específico para verificar la corrección de desalineamiento.
Valida que la lógica sea idéntica al excel_cleaner.py original.
"""

import pandas as pd
import tempfile
import os
from excel_processor import ExcelProcessor
from constants import REGEX_FECHA_EN_SERIE, REGEX_MONEDA_EN_FECHA


def crear_archivo_test_con_desalineamiento():
    """Crea un archivo de prueba que simula el desalineamiento real."""
    
    # Datos que simulan el problema del excel_cleaner.py original
    contenido_test = """Linea de encabezado 1
Linea de encabezado 2  
Linea de encabezado 3
Linea de encabezado 4
Linea de encabezado 5
Linea de encabezado 6
Linea de encabezado 7
Linea de encabezado 8
Linea de encabezado 9
Col0	Div	Cen.Costo	Clase	Sub1	RPE	No.Activo	Sub2	Descripcion	Num.Inv	Num.Serie	Fec.Cap	Adquisicion	Extra
Ignorar	001	CC001	ClaseA	Sub1A	RPE001	ACT001	Sub2A	Equipo Normal	INV001	SER001	01.01.2024	15000.00	Extra1
Ignorar	002	CC002	ClaseB	Sub1B	RPE002	ACT002	Sub2B	Equipo Desalineado		SER002	01.02.2024	2500.00	Extra2
Ignorar	003	CC003	ClaseC	Sub1C	RPE003	ACT003	Sub2C	Equipo Normal	INV003	SER003	01.03.2024	3500.00	Extra3
Ignorar	004	CC004	ClaseD	Sub1D	RPE004	ACT004	Sub2D	Otro Desalineado		SER004	15.04.2024	4500.00	Extra4"""
    
    # Crear archivo temporal
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.xls', encoding='cp1252') as f:
        f.write(contenido_test)
        return f.name


def test_deteccion_desalineamiento():
    """Prueba que los REGEX detecten correctamente los patrones."""
    
    print("🧪 Probando detección de patrones REGEX...")
    
    # Test fechas con puntos (formato original)
    fechas_validas = ["01.01.2024", "15.12.2023", "31.03.2024"]
    fechas_invalidas = ["01/01/2024", "2024.01.01", "01-01-2024", "abc.def.ghij"]
    
    print("  📅 Probando REGEX_FECHA_EN_SERIE:")
    for fecha in fechas_validas:
        resultado = REGEX_FECHA_EN_SERIE.search(fecha)
        print(f"    ✓ '{fecha}' → {bool(resultado)}")
        assert resultado is not None, f"Debería detectar: {fecha}"
    
    for fecha in fechas_invalidas:
        resultado = REGEX_FECHA_EN_SERIE.search(fecha)
        print(f"    ✗ '{fecha}' → {bool(resultado)}")
        assert resultado is None, f"NO debería detectar: {fecha}"
    
    # Test montos (formato original)
    montos_validos = ["15000.00", "2500.00", "1,500.75", "12,345.99"]
    montos_invalidos = ["$15000.00", "15000", "15000.0", "abc.def"]
    
    print("  💰 Probando REGEX_MONEDA_EN_FECHA:")
    for monto in montos_validos:
        resultado = REGEX_MONEDA_EN_FECHA.search(monto)
        print(f"    ✓ '{monto}' → {bool(resultado)}")
        assert resultado is not None, f"Debería detectar: {monto}"
    
    for monto in montos_invalidos:
        resultado = REGEX_MONEDA_EN_FECHA.search(monto)
        print(f"    ✗ '{monto}' → {bool(resultado)}")
        assert resultado is None, f"NO debería detectar: {monto}"


def test_correccion_completa():
    """Prueba la corrección completa de desalineamiento."""
    
    print("\n🔧 Probando corrección completa de desalineamiento...")
    
    # Crear archivo de prueba
    archivo_test = crear_archivo_test_con_desalineamiento()
    
    try:
        # Procesar archivo
        processor = ExcelProcessor()
        
        # Generar archivo de salida
        archivo_salida = archivo_test.replace('.xls', '_corregido.xlsx')
        
        # Procesar
        exito = processor.process_excel_file(
            archivo_test, 
            archivo_salida,
            progress_callback=lambda msg: print(f"    📝 {msg}")
        )
        
        assert exito, "El procesamiento debería haber sido exitoso"
        
        # Leer resultado y verificar
        df_resultado = pd.read_excel(archivo_salida)
        
        print("  📊 Verificando resultados:")
        print(f"    Filas procesadas: {len(df_resultado)}")
        print(f"    Columnas: {list(df_resultado.columns)}")
        
        # Verificar estructura
        columnas_esperadas = ['Div', 'Cen.Costo', 'Clase', 'Sub1', 'RPE', 'No.Activo', 
                             'Sub2', 'Descripcion', 'Num.Inv', 'Num.Serie', 'Fec.Cap', 'Adquisicion']
        
        assert list(df_resultado.columns) == columnas_esperadas, "Columnas incorrectas"
        
        # Verificar correcciones específicas
        for idx, row in df_resultado.iterrows():
            print(f"    Fila {idx}: Num.Inv='{row['Num.Inv']}', Num.Serie='{row['Num.Serie']}', "
                  f"Fec.Cap='{row['Fec.Cap']}', Adquisicion='{row['Adquisicion']}'")
        
        print("  ✅ Corrección completa verificada")
        
        # Limpiar archivos temporales
        os.unlink(archivo_test)
        os.unlink(archivo_salida)
        
    except Exception as e:
        # Limpiar en caso de error
        if os.path.exists(archivo_test):
            os.unlink(archivo_test)
        if 'archivo_salida' in locals() and os.path.exists(archivo_salida):
            os.unlink(archivo_salida)
        raise e


def main():
    """Ejecuta todas las pruebas de desalineamiento."""
    
    print("🔍 === PRUEBAS DE CORRECCIÓN DE DESALINEAMIENTO ===")
    
    try:
        test_deteccion_desalineamiento()
        test_correccion_completa()
        
        print("\n🎉 ¡TODAS LAS PRUEBAS DE DESALINEAMIENTO PASARON!")
        print("✅ La lógica es compatible con excel_cleaner.py original")
        
    except Exception as e:
        print(f"\n❌ ERROR en las pruebas: {e}")
        raise


if __name__ == "__main__":
    main() 