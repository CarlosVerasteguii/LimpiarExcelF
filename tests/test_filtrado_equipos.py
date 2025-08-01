"""
Pruebas para la funcionalidad de filtrado de equipos de cómputo.
Valida que el filtro "Limpiar y Pulir" funcione correctamente.
"""

import unittest
import pandas as pd
from excel_processor import ExcelProcessor
from constants import (
    MODO_LIMPIAR_COMPLETO, MODO_LIMPIAR_Y_PULIR,
    SERIAL_PREFIXES, SERIAL_SUFFIXES,
    PATRON_RPE_LINEA, PATRON_TOTAL_RPE_LINEA
)


class TestFiltradoEquipos(unittest.TestCase):
    """Pruebas para el filtrado de equipos de cómputo."""
    
    def setUp(self):
        """Configuración inicial para las pruebas."""
        self.processor = ExcelProcessor()
        
        # Crear DataFrame de prueba con datos mixtos
        self.df_test = pd.DataFrame({
            'Div': [
                'R.P.E 9ATEH ERNESTO HARO GARCIA',  # Fila de persona - CONSERVAR
                '001',                              # Activo normal
                '002',                              # Activo normal
                'Total por : R.P.E : 9ATEH',       # Total RPE - CONSERVAR
                '003',                              # Activo normal
                '004',                              # Activo normal
                '005',                              # Activo normal
                'COMISIÓN FEDERAL DE ELECTRICIDAD', # Encabezado - ELIMINAR
                '006',                              # Activo normal
            ],
            'Cen.Costo': ['CC001', 'CC002', 'CC003', 'CC004', 'CC005', 'CC006', 'CC007', '', 'CC008'],
            'Clase': ['CL1', 'CL2', 'CL3', 'CL4', 'CL5', 'CL6', 'CL7', '', 'CL8'],
            'Sub1': ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', '', 'S8'],
            'RPE': ['RPE1', 'RPE2', 'RPE3', 'RPE4', 'RPE5', 'RPE6', 'RPE7', '', 'RPE8'],
            'No.Activo': ['ACT1', 'ACT2', 'ACT3', 'ACT4', 'ACT5', 'ACT6', 'ACT7', '', 'ACT8'],
            'Sub2': ['S21', 'S22', 'S23', 'S24', 'S25', 'S26', 'S27', '', 'S28'],
            'Descripcion': ['Desc1', 'Desc2', 'Desc3', 'Desc4', 'Desc5', 'Desc6', 'Desc7', '', 'Desc8'],
            'Num.Inv': ['INV1', 'INV2', 'INV3', 'INV4', 'INV5', 'INV6', 'INV7', '', 'INV8'],
            'Num.Serie': [
                '',                    # Fila de persona - vacío
                'MJ0D123456',         # Laptop Dell - CONSERVAR
                'ABC123XYZ',          # No es equipo de cómputo - ELIMINAR
                '',                   # Total RPE - vacío  
                '5CD033789ABC',       # Laptop HP - CONSERVAR
                'FURNITURE001',       # Mobiliario - ELIMINAR
                'MXL21987654DL3',     # PC con sufijo DL3 - CONSERVAR
                '',                   # Encabezado - vacío
                'TOOL456789',         # Herramienta - ELIMINAR
            ],
            'Fec.Cap': ['', '01.01.2024', '02.01.2024', '', '03.01.2024', '04.01.2024', '05.01.2024', '', '06.01.2024'],
            'Adquisicion': ['', '10000.00', '15000.00', '', '20000.00', '5000.00', '25000.00', '', '3000.00']
        })
    
    def test_identify_computer_equipment_rows(self):
        """Prueba la identificación de filas de equipos de cómputo."""
        mask_equipos = self.processor._identify_computer_equipment_rows(self.df_test)
        
        # Verificar que se identificaron las filas correctas
        filas_equipos = self.df_test[mask_equipos]
        
        # Debe haber 3 equipos de cómputo
        self.assertEqual(len(filas_equipos), 3)
        
        # Verificar los números de serie identificados
        series_equipos = filas_equipos['Num.Serie'].tolist()
        self.assertIn('MJ0D123456', series_equipos)        # Laptop Dell
        self.assertIn('5CD033789ABC', series_equipos)      # Laptop HP
        self.assertIn('MXL21987654DL3', series_equipos)    # PC con sufijo DL3
        
        # Verificar que NO se identificaron otros
        self.assertNotIn('ABC123XYZ', series_equipos)      # No es equipo de cómputo
        self.assertNotIn('FURNITURE001', series_equipos)   # Mobiliario
        self.assertNotIn('TOOL456789', series_equipos)     # Herramienta
    
    def test_identify_person_info_rows(self):
        """Prueba la identificación de filas informativas de personas."""
        mask_personas = self.processor._identify_person_info_rows(self.df_test)
        
        # Verificar que se identificaron las filas correctas
        filas_personas = self.df_test[mask_personas]
        
        # Debe haber 2 filas de personas
        self.assertEqual(len(filas_personas), 2)
        
        # Verificar los valores de Div identificados
        div_personas = filas_personas['Div'].tolist()
        self.assertIn('R.P.E 9ATEH ERNESTO HARO GARCIA', div_personas)
        self.assertIn('Total por : R.P.E : 9ATEH', div_personas)
    
    def test_filter_computer_equipment(self):
        """Prueba el filtrado completo de equipos de cómputo."""
        df_filtrado, stats = self.processor._filter_computer_equipment(self.df_test)
        
        # Verificar estadísticas
        self.assertEqual(stats['conservadas'], 5)  # 3 equipos + 2 personas
        self.assertEqual(stats['eliminadas'], 4)   # 4 filas eliminadas
        self.assertEqual(stats['equipos_computo'], 3)
        self.assertEqual(stats['info_personas'], 2)
        
        # Verificar que se conservaron las filas correctas
        self.assertEqual(len(df_filtrado), 5)
        
        # Verificar que las filas de equipos de cómputo están presentes
        equipos_en_filtrado = df_filtrado[df_filtrado['Num.Serie'].isin(['MJ0D123456', '5CD033789ABC', 'MXL21987654DL3'])]
        self.assertEqual(len(equipos_en_filtrado), 3)
        
        # Verificar que las filas de personas están presentes
        personas_en_filtrado = df_filtrado[df_filtrado['Div'].str.startswith(('R.P.E ', 'Total por : R.P.E :'), na=False)]
        self.assertEqual(len(personas_en_filtrado), 2)
    
    def test_serial_pattern_matching(self):
        """Prueba los patrones específicos de números de serie."""
        # Números de serie que DEBEN ser identificados como equipos de cómputo
        series_validos = [
            'MJ0D123456',           # Dell - prefijo
            '5CD033ABCDEF',         # HP - prefijo
            'MXL21987654',          # Prefijo MXL21
            'CND123456789',         # Dell adicional - prefijo
            'FVFZABC123',           # HP adicional - prefijo
            'C02MACBOOK123',        # Apple - prefijo
            '2UAPROBOOK456',        # HP ProBook - prefijo
            'MXQDINSPIR789',        # Dell Inspiron - prefijo
            'BXLMHPPC123',          # HP PC - prefijo
            'ANYTHINGDL3',          # Dell PC - sufijo
            'LAPTOP123DL3',         # Cualquier cosa con sufijo DL3
        ]
        
        # Números de serie que NO deben ser identificados
        series_invalidos = [
            'FURNITURE123',         # Mobiliario
            'CHAIR456',             # Silla
            'TOOL789',              # Herramienta
            'AC001',                # Aire acondicionado
            'PRINTER123',           # Impresora
            '',                     # Vacío
            'nan',                  # NaN como string
        ]
        
        # Crear DataFrame de prueba
        test_data = {
            'Div': ['001'] * (len(series_validos) + len(series_invalidos)),
            'Cen.Costo': ['CC'] * (len(series_validos) + len(series_invalidos)),
            'Clase': ['CL'] * (len(series_validos) + len(series_invalidos)),
            'Sub1': ['S1'] * (len(series_validos) + len(series_invalidos)),
            'RPE': ['RPE'] * (len(series_validos) + len(series_invalidos)),
            'No.Activo': ['ACT'] * (len(series_validos) + len(series_invalidos)),
            'Sub2': ['S2'] * (len(series_validos) + len(series_invalidos)),
            'Descripcion': ['Desc'] * (len(series_validos) + len(series_invalidos)),
            'Num.Inv': ['INV'] * (len(series_validos) + len(series_invalidos)),
            'Num.Serie': series_validos + series_invalidos,
            'Fec.Cap': ['01.01.2024'] * (len(series_validos) + len(series_invalidos)),
            'Adquisicion': ['10000.00'] * (len(series_validos) + len(series_invalidos))
        }
        
        df_test_patterns = pd.DataFrame(test_data)
        
        # Aplicar identificación
        mask_equipos = self.processor._identify_computer_equipment_rows(df_test_patterns)
        
        # Verificar resultados
        equipos_identificados = df_test_patterns[mask_equipos]['Num.Serie'].tolist()
        equipos_no_identificados = df_test_patterns[~mask_equipos]['Num.Serie'].tolist()
        
        # Todos los válidos deben estar identificados
        for serie in series_validos:
            self.assertIn(serie, equipos_identificados, f"Serie válida {serie} no fue identificada")
        
        # Ninguno de los inválidos debe estar identificado
        for serie in series_invalidos:
            self.assertIn(serie, equipos_no_identificados, f"Serie inválida {serie} fue identificada incorrectamente")
    
    def test_person_info_patterns(self):
        """Prueba los patrones de información de personas."""
        # Patrones que DEBEN ser identificados como información de personas
        div_validos = [
            'R.P.E 9ATEH ERNESTO HARO GARCIA',
            'R.P.E 1234 JUAN PEREZ LOPEZ',
            'Total por : R.P.E : 9ATEH : ERNESTO HARO GARCIA',
            'Total por : R.P.E : 1234 : MARIA GONZALEZ',
        ]
        
        # Patrones que NO deben ser identificados
        div_invalidos = [
            '001',                              # Código de activo
            'COMISIÓN FEDERAL DE ELECTRICIDAD', # Encabezado
            'Hoja: 1',                          # Información de hoja
            'TOTAL GENERAL',                    # Total general
            '',                                 # Vacío
            'nan',                              # NaN como string
        ]
        
        # Crear DataFrame de prueba
        test_data = {
            'Div': div_validos + div_invalidos,
            'Cen.Costo': ['CC'] * (len(div_validos) + len(div_invalidos)),
            'Clase': ['CL'] * (len(div_validos) + len(div_invalidos)),
            'Sub1': ['S1'] * (len(div_validos) + len(div_invalidos)),
            'RPE': ['RPE'] * (len(div_validos) + len(div_invalidos)),
            'No.Activo': ['ACT'] * (len(div_validos) + len(div_invalidos)),
            'Sub2': ['S2'] * (len(div_validos) + len(div_invalidos)),
            'Descripcion': ['Desc'] * (len(div_validos) + len(div_invalidos)),
            'Num.Inv': ['INV'] * (len(div_validos) + len(div_invalidos)),
            'Num.Serie': ['SN'] * (len(div_validos) + len(div_invalidos)),
            'Fec.Cap': ['01.01.2024'] * (len(div_validos) + len(div_invalidos)),
            'Adquisicion': ['10000.00'] * (len(div_validos) + len(div_invalidos))
        }
        
        df_test_patterns = pd.DataFrame(test_data)
        
        # Aplicar identificación
        mask_personas = self.processor._identify_person_info_rows(df_test_patterns)
        
        # Verificar resultados
        personas_identificadas = df_test_patterns[mask_personas]['Div'].tolist()
        personas_no_identificadas = df_test_patterns[~mask_personas]['Div'].tolist()
        
        # Todos los válidos deben estar identificados
        for div in div_validos:
            self.assertIn(div, personas_identificadas, f"Div válido '{div}' no fue identificado")
        
        # Ninguno de los inválidos debe estar identificado
        for div in div_invalidos:
            self.assertIn(div, personas_no_identificadas, f"Div inválido '{div}' fue identificado incorrectamente")


if __name__ == '__main__':
    # Ejecutar pruebas
    unittest.main(verbosity=2) 