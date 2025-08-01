#!/usr/bin/env python3
"""
Script de demostración de la funcionalidad "Limpiar y Pulir".
Muestra la diferencia entre los modos de procesamiento.
"""

import pandas as pd
from excel_processor import ExcelProcessor
from constants import MODO_LIMPIAR_COMPLETO, MODO_LIMPIAR_Y_PULIR

def crear_datos_demo():
    """Crea datos de demostración que simulan un archivo Excel procesado."""
    return pd.DataFrame({
        'Div': [
            'R.P.E 9ATEH ERNESTO HARO GARCIA',  # Persona - CONSERVAR
            '001',                              # Activo normal
            '002',                              # Activo normal  
            '003',                              # Activo normal
            'Total por : R.P.E : 9ATEH',       # Total - CONSERVAR
            '004',                              # Activo normal
            '005',                              # Activo normal
            '006',                              # Activo normal
            'COMISIÓN FEDERAL DE ELECTRICIDAD', # Encabezado - ELIMINAR
            '007',                              # Activo normal
        ],
        'Cen.Costo': ['CC001', 'CC002', 'CC003', 'CC004', 'CC005', 'CC006', 'CC007', 'CC008', '', 'CC009'],
        'Clase': ['CL1', 'CL2', 'CL3', 'CL4', 'CL5', 'CL6', 'CL7', 'CL8', '', 'CL9'],
        'Sub1': ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', '', 'S9'],
        'RPE': ['9ATEH', '9ATEH', '9ATEH', '9ATEH', '9ATEH', '9ATEH', '9ATEH', '9ATEH', '', '9ATEH'],
        'No.Activo': ['', 'L001', 'M001', 'P001', '', 'L002', 'H001', 'M002', '', 'T001'],
        'Sub2': ['', 'S21', 'S22', 'S23', '', 'S24', 'S25', 'S26', '', 'S27'],
        'Descripcion': [
            '', 
            'LAPTOP DELL INSPIRON 15', 
            'MESA DE TRABAJO METALICA',
            'PC DELL OPTIPLEX 7090',
            '', 
            'LAPTOP HP PROBOOK 450',
            'HERRAMIENTA DESTORNILLADOR',
            'SILLA EJECUTIVA NEGRA',
            '',
            'TALADRO ELECTRICO'
        ],
        'Num.Inv': ['', 'INV001', 'INV002', 'INV003', '', 'INV004', 'INV005', 'INV006', '', 'INV007'],
        'Num.Serie': [
            '',                    # Persona - vacío
            'MJ0D123456',         # Laptop Dell - CONSERVAR
            'FURNITURE001',       # Mesa - ELIMINAR
            'DESKTOP123DL3',      # PC Dell - CONSERVAR
            '',                   # Total - vacío
            '5CD033789ABC',       # Laptop HP - CONSERVAR
            'TOOL456789',         # Herramienta - ELIMINAR
            'CHAIR001',           # Silla - ELIMINAR
            '',                   # Encabezado - vacío
            'DRILL999',           # Taladro - ELIMINAR
        ],
        'Fec.Cap': ['', '01.01.2024', '15.03.2023', '10.06.2024', '', '05.02.2024', '20.01.2023', '12.04.2023', '', '08.07.2023'],
        'Adquisicion': ['', '25000.00', '3500.00', '18000.00', '', '22000.00', '150.00', '1200.00', '', '800.00']
    })

def demostrar_diferencias():
    """Demuestra las diferencias entre los modos de procesamiento."""
    
    print("🔧 DEMOSTRACIÓN: Modos de Procesamiento de Excel")
    print("=" * 60)
    
    # Crear datos de demostración
    df_original = crear_datos_demo()
    print(f"\n📊 Datos originales: {len(df_original)} filas")
    print("\nContenido del archivo simulado:")
    print("-" * 40)
    for idx, row in df_original.iterrows():
        desc = row['Descripcion'] if row['Descripcion'] else "(Info de persona/total)"
        serie = row['Num.Serie'] if row['Num.Serie'] else "(vacío)"
        print(f"{idx+1:2d}. {desc:<30} | S/N: {serie}")
    
    # Crear procesador
    processor = ExcelProcessor()
    
    # Simular filtrado (ya que no tenemos archivo real)
    print("\n" + "="*60)
    print("⚡ SIMULANDO MODO: Limpiar y Pulir (Solo Equipos TI)")
    print("="*60)
    
    df_filtrado, stats = processor._filter_computer_equipment(df_original)
    
    print(f"\n📈 ESTADÍSTICAS DE FILTRADO:")
    print(f"   • Filas originales:     {len(df_original)}")
    print(f"   • Filas conservadas:    {stats['conservadas']}")
    print(f"   • Filas eliminadas:     {stats['eliminadas']}")
    print(f"   • Equipos de cómputo:   {stats['equipos_computo']}")
    print(f"   • Info de personas:     {stats['info_personas']}")
    print(f"   • Reducción:            {(stats['eliminadas']/len(df_original)*100):.1f}%")
    
    print(f"\n✅ DATOS CONSERVADOS ({len(df_filtrado)} filas):")
    print("-" * 50)
    for idx, row in df_filtrado.iterrows():
        desc = row['Descripcion'] if row['Descripcion'] else "(Info de persona/total)"
        serie = row['Num.Serie'] if row['Num.Serie'] else "(vacío)"
        
        # Determinar tipo
        if row['Div'].startswith(('R.P.E ', 'Total por : R.P.E :')):
            tipo = "👥 PERSONA"
        else:
            tipo = "💻 EQUIPO TI"
        
        print(f"   {tipo} | {desc:<30} | S/N: {serie}")
    
    # Mostrar qué se eliminó
    df_eliminado = df_original[~df_original.index.isin(df_filtrado.index)]
    print(f"\n❌ DATOS ELIMINADOS ({len(df_eliminado)} filas):")
    print("-" * 50)
    for idx, row in df_eliminado.iterrows():
        desc = row['Descripcion'] if row['Descripcion'] else "(Encabezado/basura)"
        serie = row['Num.Serie'] if row['Num.Serie'] else "(vacío)"
        print(f"   🗑️  OTROS   | {desc:<30} | S/N: {serie}")
    
    print("\n" + "="*60)
    print("🎯 COMPARACIÓN DE RESULTADOS")
    print("="*60)
    print(f"🔧 Modo COMPLETO:")
    print(f"   • Conserva:  {len(df_original)} filas (100%)")
    print(f"   • Incluye:   Todos los activos + personas + basura")
    print(f"   • Uso:       Inventarios generales")
    
    print(f"\n⚡ Modo PULIR (Solo Equipos TI):")
    print(f"   • Conserva:  {len(df_filtrado)} filas ({len(df_filtrado)/len(df_original)*100:.1f}%)")
    print(f"   • Incluye:   Solo equipos de cómputo + personas")
    print(f"   • Uso:       Aplicación web de mantenimiento TI")
    print(f"   • Beneficio: Archivos más pequeños, búsquedas más rápidas")
    
    print("\n🔍 PATRONES DE NÚMEROS DE SERIE RECONOCIDOS:")
    print("-" * 50)
    print("✅ Prefijos: MJ0D, 5CD033, MXL21, CND, FVFZ, C02, 2UA, MXQD, BXLM")
    print("✅ Sufijos:  DL3")
    print("❌ Otros:    Cualquier patrón no incluido se elimina")
    
    print("\n" + "="*60)
    print("✨ ¡Demostración completada!")
    print("✨ La nueva funcionalidad está lista para usar.")
    print("="*60)

if __name__ == "__main__":
    demostrar_diferencias() 