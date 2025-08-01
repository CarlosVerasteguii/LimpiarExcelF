"""
Constantes para el procesamiento de archivos Excel crudos.
Estas constantes deben ser idénticas a las del excel_cleaner.py original
para mantener compatibilidad con la aplicación web.
"""

import re
from typing import List, Pattern

# Configuración de codificación del archivo origen
CODIFICACION: str = 'cp1252'

# Número de líneas a ignorar al inicio del archivo
LINEAS_A_IGNORAR_AL_INICIO: int = 9

# Nombres de columnas esperados en el archivo procesado
NOMBRES_COLUMNAS_ESPERADOS: List[str] = [
    'Div', 'Cen.Costo', 'Clase', 'Sub1', 'RPE', 'No.Activo', 
    'Sub2', 'Descripcion', 'Num.Inv', 'Num.Serie', 'Fec.Cap', 'Adquisicion'
]

# Índices de las columnas a seleccionar (1-12, excluyendo la columna 0)
INDICES_COLUMNAS_A_SELECCIONAR: List[int] = list(range(1, 13))

# Expresiones regulares EXACTAS del excel_cleaner.py original
# Con anclas ^ y $ para match exacto de toda la celda
REGEX_FECHA_EN_SERIE: Pattern[str] = re.compile(r'^\d{2}\.\d{2}\.\d{4}$')     # Formato: DD.MM.YYYY
REGEX_MONEDA_EN_FECHA: Pattern[str] = re.compile(r'^[\d,\s]*\.\d{2}$')       # Formato: ##,###.## (sin $)

# Configuración de archivos de salida
EXTENSION_ARCHIVO_LIMPIO: str = '.xlsx'
SUFIJO_ARCHIVO_LIMPIO: str = '_limpio'

# Configuración de la interfaz
TITULO_APLICACION: str = "Herramienta de Limpieza de Excel - CFE"
VENTANA_ANCHO: int = 700
VENTANA_ALTO: int = 500

# =============================================================================
# NUEVA FUNCIONALIDAD: "LIMPIAR Y PULIR" - FILTRADO DE EQUIPOS DE CÓMPUTO
# =============================================================================

# Patrones de números de serie para equipos de cómputo relevantes
# Basados en SERIAL_PREFIX_MAPPING de la aplicación web original
SERIAL_PATTERNS_EQUIPOS_COMPUTO: List[str] = [
    'MJ0D',      # Laptops Dell
    '5CD033',    # Laptops HP 
    'DL3',       # PCs Dell (sufijo)
    'MXL21',     # Laptops diversas marcas
    'CND',       # Laptops Dell adicionales
    'FVFZ',      # Laptops HP adicionales  
    'C02',       # MacBooks/iMacs
    '2UA',       # Laptops HP ProBook
    'MXQD',      # Laptops Dell Inspiron
    'BXLM'       # PCs HP
]

# Prefijos que se buscan al INICIO del número de serie
SERIAL_PREFIXES: List[str] = [
    'MJ0D', '5CD033', 'MXL21'
]

# Sufijos que se buscan al FINAL del número de serie
SERIAL_SUFFIXES: List[str] = [
    'DL3'
]

# Patrones para identificar filas informativas de personas
PATRON_RPE_LINEA: str = 'R.P.E '
PATRON_TOTAL_RPE_LINEA: str = 'Total por : R.P.E :'

# Modo de procesamiento
MODO_LIMPIAR_COMPLETO: str = 'completo'
MODO_LIMPIAR_Y_PULIR: str = 'pulir'
MODO_LIMPIAR_Y_PULIR_SECUENCIAL: str = 'limpiar_y_pulir'

# Paleta de colores CFE
CFE_VERDE_PRIMARIO: str = "#008E60"
CFE_VERDE_CLARO: str = "#00A575"
CFE_VERDE_MUY_CLARO: str = "#E6F4EF"
CFE_BLANCO: str = "#FFFFFF"
CFE_GRIS_CLARO: str = "#F5F5F5"
CFE_GRIS_MEDIO: str = "#BDBDBD"
CFE_GRIS_OSCURO: str = "#4A4A4A"
CFE_NEGRO_TEXTO: str = "#333333" 