"""
Módulo de procesamiento de archivos Excel.
Contiene la lógica de negocio para limpiar y estructurar archivos Excel crudos.
"""

import os
import io
import re
import threading
from datetime import datetime
from pathlib import Path
from typing import Optional, Callable, Any
from queue import Queue

import pandas as pd

from constants import (
    CODIFICACION, LINEAS_A_IGNORAR_AL_INICIO, NOMBRES_COLUMNAS_ESPERADOS,
    INDICES_COLUMNAS_A_SELECCIONAR, REGEX_FECHA_EN_SERIE, REGEX_MONEDA_EN_FECHA,
    EXTENSION_ARCHIVO_LIMPIO, SUFIJO_ARCHIVO_LIMPIO,
    SERIAL_PREFIXES, SERIAL_SUFFIXES, PATRON_RPE_LINEA, PATRON_TOTAL_RPE_LINEA,
    MODO_LIMPIAR_COMPLETO, MODO_LIMPIAR_Y_PULIR
)


class ExcelProcessor:
    """
    Procesador de archivos Excel para limpiar y estructurar datos.
    Mantiene compatibilidad con el excel_cleaner.py original.
    """
    
    def __init__(self):
        """Inicializa el procesador de Excel."""
        self.is_processing: bool = False
        self._stop_requested: bool = False
    
    def process_excel_file(
        self, 
        input_file_path: str, 
        output_file_path: Optional[str] = None,
        processing_mode: str = MODO_LIMPIAR_COMPLETO,
        progress_callback: Optional[Callable[[str], None]] = None,
        error_callback: Optional[Callable[[str], None]] = None
    ) -> bool:
        """
        Procesa un archivo Excel crudo y genera un archivo limpio.
        
        Args:
            input_file_path: Ruta del archivo Excel crudo a procesar
            output_file_path: Ruta del archivo de salida (opcional)
            processing_mode: Modo de procesamiento ('completo' o 'pulir')
            progress_callback: Función para reportar progreso
            error_callback: Función para reportar errores
            
        Returns:
            bool: True si el procesamiento fue exitoso, False en caso contrario
        """
        try:
            self.is_processing = True
            self._stop_requested = False
            
            if progress_callback:
                progress_callback("Iniciando procesamiento...")
            
            # Validar archivo de entrada
            if not self._validate_input_file(input_file_path):
                if error_callback:
                    error_callback("El archivo de entrada no es válido")
                return False
            
            # Generar ruta de salida si no se especifica
            if output_file_path is None:
                output_file_path = self._generate_output_path(input_file_path)
            
            if progress_callback:
                progress_callback("Leyendo archivo de entrada...")
            
            # Procesar el archivo con la lógica completa
            result = self._process_file_internal(
                input_file_path, 
                output_file_path, 
                processing_mode,
                progress_callback
            )
            
            if result and progress_callback:
                if result.startswith(output_file_path) or "ALTERNATIVO:" in str(result):
                    progress_callback(f"Procesamiento completado: {result}")
            
            return result  # Retorna la ruta del archivo guardado o False si falló
            
        except Exception as e:
            if error_callback:
                error_callback(f"Error durante el procesamiento: {str(e)}")
            return False
        finally:
            self.is_processing = False
    
    def process_excel_file_worker(
        self,
        input_file_path: str,
        output_file_path: Optional[str] = None,
        processing_mode: str = MODO_LIMPIAR_COMPLETO,
        result_queue: Optional[Queue] = None,
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> None:
        """
        Versión worker para procesamiento en hilos separados.
        Mantiene compatibilidad con la implementación original.
        
        Args:
            input_file_path: Ruta del archivo Excel crudo
            output_file_path: Ruta del archivo de salida
            processing_mode: Modo de procesamiento ('completo' o 'pulir')
            result_queue: Cola para comunicar resultados
            progress_callback: Función para reportar progreso
        """
        def error_callback(error_msg: str) -> None:
            if result_queue:
                result_queue.put(("error", error_msg))
        
        result = self.process_excel_file(
            input_file_path, 
            output_file_path, 
            processing_mode,
            progress_callback, 
            error_callback
        )
        
        if result_queue:
            if result:  # Si retorna una ruta (string no vacío) es éxito
                print(f"🧵 [DEBUG] Worker completado exitosamente: {result}")
                result_queue.put(("success", result))
            else:
                print(f"🧵 [DEBUG] Worker falló")
                result_queue.put(("error", "Error en el procesamiento"))
    
    def stop_processing(self) -> None:
        """Solicita detener el procesamiento actual."""
        self._stop_requested = True
    
    def _validate_input_file(self, file_path: str) -> bool:
        """
        Valida que el archivo de entrada exista y sea accesible.
        
        Args:
            file_path: Ruta del archivo a validar
            
        Returns:
            bool: True si el archivo es válido
        """
        return os.path.exists(file_path) and os.path.isfile(file_path)
    
    def _generate_output_path(self, input_path: str) -> str:
        """
        Genera la ruta de salida basada en el archivo de entrada.
        
        Args:
            input_path: Ruta del archivo de entrada
            
        Returns:
            str: Ruta sugerida para el archivo de salida
        """
        input_file = Path(input_path)
        output_name = f"{input_file.stem}{SUFIJO_ARCHIVO_LIMPIO}{EXTENSION_ARCHIVO_LIMPIO}"
        return str(input_file.parent / output_name)
    
    def _process_file_internal(
        self, 
        input_path: str, 
        output_path: str, 
        processing_mode: str,
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> bool:
        """
        Lógica interna completa de procesamiento del archivo.
        Detecta automáticamente el formato (.xls vs .xlsx) y aplica el procesamiento apropiado.
        
        Args:
            input_path: Ruta del archivo de entrada
            output_path: Ruta del archivo de salida
            processing_mode: Modo de procesamiento ('completo' o 'pulir')
            progress_callback: Función para reportar progreso
            
        Returns:
            bool: True si el procesamiento fue exitoso
        """
        try:
            # LOGGING INICIAL
            print(f"🔧 [DEBUG] Iniciando procesamiento interno...")
            print(f"📁 [DEBUG] Archivo entrada: {input_path}")
            print(f"📁 [DEBUG] Archivo salida: {output_path}")
            print(f"⚙️ [DEBUG] Modo: {processing_mode}")
            
            # DETECCIÓN DE FORMATO
            input_file = Path(input_path)
            file_extension = input_file.suffix.lower()
            print(f"📄 [DEBUG] Extensión detectada: {file_extension}")
            
            # Verificar si se solicitó detener
            if self._stop_requested:
                print("❌ [DEBUG] Procesamiento cancelado por usuario")
                return False
            
            if progress_callback:
                progress_callback("Analizando formato de archivo...")
            
            # PROCESAMIENTO SEGÚN FORMATO
            if file_extension == '.xls':
                print(f"📊 [DEBUG] Procesando como archivo .xls (formato texto)")
                df_limpio = self._process_xls_format(input_path, progress_callback)
            elif file_extension == '.xlsx':
                print(f"📊 [DEBUG] Procesando como archivo .xlsx (formato Excel moderno)")
                df_limpio = self._process_xlsx_format(input_path, progress_callback)
            else:
                print(f"❌ [DEBUG] ERROR: Formato no soportado: {file_extension}")
                raise ValueError(f"Formato de archivo no soportado: {file_extension}. Solo se admiten .xls y .xlsx")
            
            if df_limpio is None or df_limpio.empty:
                print(f"❌ [DEBUG] ERROR: DataFrame vacío después del procesamiento")
                raise ValueError("No se generaron datos válidos durante el procesamiento")
            
            print(f"✅ [DEBUG] Procesamiento de formato completado. Shape: {df_limpio.shape}")
            
            if self._stop_requested:
                print("❌ [DEBUG] Procesamiento cancelado después del procesamiento de formato")
                return False
            
            # PASO 6: Filtrado de equipos de cómputo (solo en modo 'pulir')
            if processing_mode == MODO_LIMPIAR_Y_PULIR:
                print(f"⚡ [DEBUG] PASO 6: Aplicando filtro de equipos de cómputo...")
                if progress_callback:
                    progress_callback("Aplicando filtro de equipos de cómputo...")
                
                df_filtrado, stats = self._filter_computer_equipment(df_limpio)
                df_limpio = df_filtrado
                
                print(f"✅ [DEBUG] Filtrado completado. Stats: {stats}")
                if progress_callback:
                    progress_callback(f"Filtrado completado: {stats['conservadas']} filas conservadas, {stats['eliminadas']} eliminadas")
            else:
                print(f"📋 [DEBUG] PASO 6: Saltando filtrado (modo completo)")
            
            if self._stop_requested:
                print("❌ [DEBUG] Procesamiento cancelado en PASO 6")
                return False
            
            if progress_callback:
                progress_callback("Guardando archivo procesado...")
            
            # PASO 7: Validaciones pre-guardado
            print(f"🔍 [DEBUG] PASO 7: Validaciones pre-guardado...")
            print(f"📁 [DEBUG] Ruta de salida: {output_path}")
            print(f"📊 [DEBUG] DataFrame final shape: {df_limpio.shape}")
            print(f"📊 [DEBUG] DataFrame final columnas: {list(df_limpio.columns)}")
            print(f"📊 [DEBUG] DataFrame final filas no vacías: {df_limpio.dropna(how='all').shape[0]}")
            
            # PASO 8: Guardado del archivo limpio
            print(f"💾 [DEBUG] PASO 8: Guardando archivo limpio...")
            final_path = self._save_clean_file(df_limpio, output_path)
            
            # Verificar tipo de resultado
            if final_path.startswith("ALTERNATIVO:"):
                actual_path = final_path.replace("ALTERNATIVO:", "")
                print(f"⚠️ [DEBUG] Archivo guardado en ubicación alternativa: {actual_path}")
                if progress_callback:
                    progress_callback(f"Archivo guardado en ubicación alternativa: {actual_path}")
                print(f"🎉 [DEBUG] Procesamiento completado con ubicación alternativa")
                return actual_path  # Retornar ruta alternativa como éxito
            else:
                print(f"✅ [DEBUG] Archivo guardado en ubicación original: {final_path}")
                if progress_callback:
                    progress_callback(f"Archivo limpio guardado: {final_path}")
                print(f"🎉 [DEBUG] Procesamiento completado exitosamente")
                return final_path  # Retornar ruta original como éxito
            
        except Exception as e:
            print(f"❌ [DEBUG] ERROR CRÍTICO en _process_file_internal:")
            print(f"❌ [DEBUG] Tipo de error: {type(e).__name__}")
            print(f"❌ [DEBUG] Mensaje: {str(e)}")
            print(f"❌ [DEBUG] Archivo de entrada: {input_path}")
            print(f"❌ [DEBUG] Archivo de salida: {output_path}")
            import traceback
            print(f"❌ [DEBUG] Traceback completo:")
            traceback.print_exc()
            
            if progress_callback:
                progress_callback(f"Error: {str(e)}")
            return False
    
    def _process_xls_format(
        self, 
        input_path: str, 
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> pd.DataFrame:
        """
        Procesa archivos .xls usando el método original (lectura como texto).
        
        Args:
            input_path: Ruta del archivo .xls
            progress_callback: Función para reportar progreso
            
        Returns:
            pd.DataFrame: DataFrame limpio procesado
        """
        if progress_callback:
            progress_callback("Leyendo archivo .xls como texto...")
        
        # PASO 1: Pre-procesamiento del archivo de entrada
        print(f"📖 [DEBUG] PASO 1: Pre-procesando archivo .xls...")
        contenido_preprocesado = self._preprocess_input_file(input_path)
        print(f"✅ [DEBUG] Pre-procesamiento completado. Tamaño contenido: {len(contenido_preprocesado)} caracteres")
        
        if self._stop_requested:
            return None
        
        if progress_callback:
            progress_callback("Analizando estructura de datos...")
        
        # PASO 2: Lectura con pandas
        print(f"🐼 [DEBUG] PASO 2: Leyendo datos con pandas...")
        df_raw = self._read_raw_data(contenido_preprocesado)
        
        if df_raw is None or df_raw.empty:
            print(f"❌ [DEBUG] ERROR: DataFrame vacío después de lectura")
            raise ValueError("No se pudieron leer datos válidos del archivo .xls")
        
        print(f"✅ [DEBUG] Lectura pandas completada. Shape: {df_raw.shape}")
        
        return self._process_dataframe_common(df_raw, progress_callback)
    
    def _process_xlsx_format(
        self, 
        input_path: str, 
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> pd.DataFrame:
        """
        Procesa archivos .xlsx usando pandas directamente.
        Detecta si el archivo ya está procesado o es un archivo crudo.
        
        Args:
            input_path: Ruta del archivo .xlsx
            progress_callback: Función para reportar progreso
            
        Returns:
            pd.DataFrame: DataFrame limpio procesado
        """
        if progress_callback:
            progress_callback("Leyendo archivo .xlsx con Excel engine...")
        
        try:
            # PASO 1: Lectura directa del archivo .xlsx
            print(f"📖 [DEBUG] PASO 1: Leyendo archivo .xlsx directamente...")
            
            # Intentar leer con diferentes engines
            df_raw = None
            engines = ['openpyxl', 'xlrd']
            
            for engine in engines:
                try:
                    print(f"🔧 [DEBUG] Intentando con engine: {engine}")
                    df_raw = pd.read_excel(
                        input_path,
                        engine=engine,
                        skiprows=LINEAS_A_IGNORAR_AL_INICIO,
                        header=None
                    )
                    print(f"✅ [DEBUG] Lectura exitosa con engine: {engine}")
                    break
                except Exception as e:
                    print(f"❌ [DEBUG] Error con engine {engine}: {e}")
                    continue
            
            if df_raw is None:
                raise ValueError("No se pudo leer el archivo .xlsx con ningún engine disponible")
            
            if df_raw.empty:
                print(f"❌ [DEBUG] ERROR: DataFrame vacío después de lectura .xlsx")
                raise ValueError("No se pudieron leer datos válidos del archivo .xlsx")
            
            print(f"✅ [DEBUG] Lectura .xlsx completada. Shape: {df_raw.shape}")
            print(f"📊 [DEBUG] Columnas disponibles: {df_raw.shape[1]}")
            print(f"📊 [DEBUG] Filas leídas: {df_raw.shape[0]}")
            
            # DETECCIÓN: Verificar si el archivo ya está procesado
            if self._is_already_processed_xlsx(df_raw):
                print(f"🎯 [DEBUG] ARCHIVO YA PROCESADO DETECTADO")
                if progress_callback:
                    progress_callback("Archivo ya procesado detectado, aplicando solo filtros...")
                return self._process_already_clean_xlsx(df_raw, progress_callback)
            else:
                print(f"📋 [DEBUG] ARCHIVO CRUDO DETECTADO")
                if progress_callback:
                    progress_callback("Archivo crudo detectado, aplicando procesamiento completo...")
                return self._process_dataframe_common(df_raw, progress_callback)
            
        except Exception as e:
            print(f"❌ [DEBUG] Error procesando archivo .xlsx: {e}")
            raise ValueError(f"Error al procesar archivo .xlsx: {str(e)}")
    
    def _is_already_processed_xlsx(self, df: pd.DataFrame) -> bool:
        """
        Detecta si un archivo .xlsx ya está procesado verificando la estructura de columnas.
        
        Args:
            df: DataFrame a verificar (ya leído con skiprows)
            
        Returns:
            bool: True si el archivo ya está procesado
        """
        try:
            # Criterio 1: Número de columnas
            expected_columns = len(NOMBRES_COLUMNAS_ESPERADOS)
            if df.shape[1] == expected_columns:
                print(f"✅ [DEBUG] Criterio columnas: {df.shape[1]} == {expected_columns}")
                
                # NUEVO ENFOQUE: Buscar headers en el archivo original sin skiprows
                # Ya que skiprows puede estar saltando los headers
                print(f"🔍 [DEBUG] Buscando headers en archivo original...")
                if self._has_headers_in_original_xlsx(df):
                    print(f"🎯 [DEBUG] ARCHIVO YA PROCESADO (headers encontrados)")
                    return True
                
                # Criterio alternativo: verificar datos vs estructura de archivo crudo
                if self._has_clean_data_structure(df):
                    print(f"🎯 [DEBUG] ARCHIVO YA PROCESADO (estructura limpia detectada)")
                    return True
            
            print(f"📋 [DEBUG] ARCHIVO CRUDO (columnas: {df.shape[1]})")
            return False
            
        except Exception as e:
            print(f"❌ [DEBUG] Error detectando si está procesado: {e}")
            return False
    
    def _has_headers_in_original_xlsx(self, df_with_skip: pd.DataFrame) -> bool:
        """
        Verifica si el archivo original tiene headers leyendo desde el inicio.
        
        Args:
            df_with_skip: DataFrame ya leído con skiprows
            
        Returns:
            bool: True si se encuentran headers en las primeras filas
        """
        try:
            # Nota: Necesitaríamos la ruta del archivo para releer, 
            # pero por ahora vamos a usar otro enfoque
            
            # Si tenemos exactamente las columnas correctas Y las primeras filas
            # contienen patrones de R.P.E (indicando que es data, no headers),
            # entonces es muy probable que sea un archivo ya limpio
            
            # Verificar las primeras 5 filas para patrones de datos limpios
            first_rows = df_with_skip.head(5)
            rpe_count = 0
            data_rows = 0
            
            for idx, row in first_rows.iterrows():
                first_cell = str(row.iloc[0]) if not pd.isna(row.iloc[0]) else ""
                
                if first_cell.startswith('R.P.E'):
                    rpe_count += 1
                elif not first_cell or first_cell.lower() == 'nan':
                    continue
                else:
                    data_rows += 1
            
            # Si encontramos patrones R.P.E, es muy probable que sea archivo limpio
            is_clean = rpe_count > 0
            print(f"🔍 [DEBUG] Análisis primeras filas: {rpe_count} R.P.E, {data_rows} datos -> {'LIMPIO' if is_clean else 'CRUDO'}")
            return is_clean
            
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando headers originales: {e}")
            return False
    
    def _has_clean_data_structure(self, df: pd.DataFrame) -> bool:
        """
        Verifica si el DataFrame tiene una estructura de datos ya limpia.
        
        Args:
            df: DataFrame a verificar
            
        Returns:
            bool: True si parece tener estructura limpia
        """
        try:
            # Un archivo limpio debe tener:
            # 1. Filas R.P.E alternadas con filas de datos
            # 2. Datos en las columnas correctas
            # 3. Estructura consistente
            
            sample_size = min(50, len(df))
            sample_df = df.head(sample_size)
            
            rpe_rows = 0
            data_rows = 0
            mixed_structure = False
            
            for idx, row in sample_df.iterrows():
                first_cell = str(row.iloc[0]) if not pd.isna(row.iloc[0]) else ""
                
                if first_cell.startswith('R.P.E'):
                    rpe_rows += 1
                    # Verificar que las otras columnas estén vacías (estructura limpia)
                    other_cells_empty = all(pd.isna(row.iloc[i]) for i in range(1, min(len(row), 6)))
                    if not other_cells_empty:
                        mixed_structure = True
                elif first_cell and not first_cell.lower() == 'nan':
                    data_rows += 1
            
            # Un archivo limpio tiene estructura ordenada con R.P.E
            is_clean_structure = (rpe_rows > 0 and data_rows > 0 and not mixed_structure)
            print(f"🔍 [DEBUG] Estructura limpia: {rpe_rows} R.P.E, {data_rows} datos, mixto: {mixed_structure} -> {'SÍ' if is_clean_structure else 'NO'}")
            
            return is_clean_structure
            
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando estructura limpia: {e}")
            return False
    
    def _process_already_clean_xlsx(
        self, 
        df: pd.DataFrame, 
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> pd.DataFrame:
        """
        Procesa un archivo .xlsx que ya está limpio.
        Solo aplica limpieza mínima y prepara para filtros.
        
        Args:
            df: DataFrame que ya está limpio
            progress_callback: Función para reportar progreso
            
        Returns:
            pd.DataFrame: DataFrame preparado
        """
        print(f"🧹 [DEBUG] Procesando archivo ya limpio...")
        
        # Si la primera fila contiene nombres de columnas, usarla como header
        if self._first_row_has_column_names(df):
            print(f"📋 [DEBUG] Usando primera fila como nombres de columnas")
            if progress_callback:
                progress_callback("Estableciendo nombres de columnas...")
            
            # Usar primera fila como nombres de columnas
            df.columns = df.iloc[0].tolist()
            df = df.drop(df.index[0]).reset_index(drop=True)
            
            print(f"✅ [DEBUG] Columnas establecidas: {list(df.columns)}")
        else:
            print(f"📋 [DEBUG] Asignando nombres de columnas esperados")
            if len(df.columns) == len(NOMBRES_COLUMNAS_ESPERADOS):
                df.columns = NOMBRES_COLUMNAS_ESPERADOS
            else:
                raise ValueError(f"Estructura de columnas inesperada: {len(df.columns)} columnas, se esperaban {len(NOMBRES_COLUMNAS_ESPERADOS)}")
        
        if progress_callback:
            progress_callback("Aplicando limpieza final...")
        
        # Aplicar limpieza básica
        df_limpio = self._final_cleanup(df)
        
        print(f"✅ [DEBUG] Archivo limpio procesado. Shape: {df_limpio.shape}")
        return df_limpio
    
    def _first_row_has_column_names(self, df: pd.DataFrame) -> bool:
        """
        Verifica si la primera fila contiene nombres de columnas.
        
        Args:
            df: DataFrame a verificar
            
        Returns:
            bool: True si la primera fila parece contener nombres de columnas
        """
        try:
            first_row = df.iloc[0].tolist()
            
            # Buscar palabras clave de nombres de columnas
            column_keywords = ['Div', 'Costo', 'Clase', 'RPE', 'Activo', 'Descripcion', 'Num.Serie', 'Fec.Cap']
            
            matches = 0
            for keyword in column_keywords:
                for cell in first_row:
                    if isinstance(cell, str) and keyword in cell:
                        matches += 1
                        break
            
            has_column_names = matches >= 3  # Al menos 3 coincidencias
            print(f"🔍 [DEBUG] Primera fila como headers: {matches} coincidencias -> {'SÍ' if has_column_names else 'NO'}")
            return has_column_names
            
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando primera fila: {e}")
            return False
    
    def _process_dataframe_common(
        self, 
        df_raw: pd.DataFrame, 
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> pd.DataFrame:
        """
        Procesamiento común para ambos formatos después de la lectura inicial.
        
        Args:
            df_raw: DataFrame crudo leído
            progress_callback: Función para reportar progreso
            
        Returns:
            pd.DataFrame: DataFrame procesado y limpio
        """
        if self._stop_requested:
            return None
        
        if progress_callback:
            progress_callback("Seleccionando y organizando columnas...")
        
        # PASO 3: Selección y renombrado de columnas
        print(f"📋 [DEBUG] PASO 3: Seleccionando y renombrando columnas...")
        df_selected = self._select_and_rename_columns(df_raw)
        print(f"✅ [DEBUG] Selección completada. Shape: {df_selected.shape}")
        print(f"📊 [DEBUG] Columnas seleccionadas: {list(df_selected.columns)}")
        
        if self._stop_requested:
            return None
        
        if progress_callback:
            progress_callback("Corrigiendo desalineamientos de datos...")
        
        # PASO 4: Corrección de desalineamiento de columnas
        print(f"🔧 [DEBUG] PASO 4: Corrigiendo desalineamientos...")
        df_corrected = self._correct_column_misalignment(df_selected)
        print(f"✅ [DEBUG] Corrección completada. Shape: {df_corrected.shape}")
        
        if self._stop_requested:
            return None
        
        if progress_callback:
            progress_callback("Aplicando limpieza final...")
        
        # PASO 5: Limpieza final de espacios
        print(f"🧹 [DEBUG] PASO 5: Aplicando limpieza final...")
        df_limpio = self._final_cleanup(df_corrected)
        print(f"✅ [DEBUG] Limpieza final completada. Shape: {df_limpio.shape}")
        
        return df_limpio
    
    def _preprocess_input_file(self, input_path: str) -> str:
        """
        Pre-procesa el archivo de entrada: lee con codificación específica y limpia tabulaciones.
        
        Args:
            input_path: Ruta del archivo de entrada
            
        Returns:
            str: Contenido pre-procesado del archivo
        """
        with open(input_path, 'r', encoding=CODIFICACION) as file:
            contenido = file.read()
        
        # Reemplazar tabulaciones múltiples por una sola tabulación
        contenido_limpio = re.sub(r'\t{2,}', '\t', contenido)
        
        return contenido_limpio
    
    def _read_raw_data(self, contenido: str) -> pd.DataFrame:
        """
        Lee los datos crudos usando pandas con los parámetros específicos.
        
        Args:
            contenido: Contenido pre-procesado del archivo
            
        Returns:
            pd.DataFrame: DataFrame con los datos leídos
        """
        # Crear un StringIO para simular un archivo
        contenido_io = io.StringIO(contenido)
        
        # Leer con pandas usando los parámetros exactos del original
        df = pd.read_csv(
            contenido_io,
            delimiter='\t',
            skiprows=LINEAS_A_IGNORAR_AL_INICIO,
            header=None,
            on_bad_lines='skip',
            engine='python'
        )
        
        return df
    
    def _select_and_rename_columns(self, df_raw: pd.DataFrame) -> pd.DataFrame:
        """
        Selecciona las columnas específicas y les asigna los nombres correctos.
        
        Args:
            df_raw: DataFrame con los datos crudos
            
        Returns:
            pd.DataFrame: DataFrame con las columnas seleccionadas y renombradas
        """
        # Verificar que tenemos suficientes columnas
        max_index = max(INDICES_COLUMNAS_A_SELECCIONAR)
        if df_raw.shape[1] <= max_index:
            raise ValueError(f"El archivo no tiene suficientes columnas. Se esperaban al menos {max_index + 1} columnas.")
        
        # Seleccionar las columnas específicas (índices 1-12, excluyendo 0)
        df_selected = df_raw.iloc[:, INDICES_COLUMNAS_A_SELECCIONAR].copy()
        
        # Asignar nombres de columnas
        df_selected.columns = NOMBRES_COLUMNAS_ESPERADOS
        
        return df_selected
    
    def _correct_column_misalignment(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Corrige el desalineamiento de columnas usando las expresiones regulares.
        
        Args:
            df: DataFrame con las columnas seleccionadas
            
        Returns:
            pd.DataFrame: DataFrame con los desalineamientos corregidos
        """
        df_corrected = df.copy()
        
        # Identificar filas desalineadas
        filas_desalineadas = self._identify_misaligned_rows(df_corrected)
        
        if len(filas_desalineadas) > 0:
            # Aplicar corrección de desalineamiento
            df_corrected = self._apply_misalignment_correction(df_corrected, filas_desalineadas)
        
        return df_corrected
    
    def _identify_misaligned_rows(self, df: pd.DataFrame) -> list:
        """
        Identifica las filas que tienen desalineamiento de datos usando los REGEX EXACTOS del original.
        Detecta cuando Num.Inv está vacío y los datos se han desplazado hacia la izquierda.
        
        Criterios de detección (idénticos al excel_cleaner.py original):
        1. Fecha con formato DD.MM.YYYY en columna Num.Serie (debería estar en Fec.Cap)
        2. Monto con formato ##,###.## en columna Fec.Cap (debería estar en Adquisicion)
        
        Args:
            df: DataFrame a analizar
            
        Returns:
            list: Lista de índices de filas desalineadas
        """
        filas_desalineadas = []
        
        for idx, row in df.iterrows():
            # Convertir valores a string, manejando NaN y valores nulos
            num_serie_str = str(row['Num.Serie']).strip() if pd.notna(row['Num.Serie']) else ""
            fec_cap_str = str(row['Fec.Cap']).strip() if pd.notna(row['Fec.Cap']) else ""
            
            # Limpiar "nan" strings que vienen de pandas
            if num_serie_str.lower() == 'nan':
                num_serie_str = ""
            if fec_cap_str.lower() == 'nan':
                fec_cap_str = ""
            
            # Criterio 1: fecha con puntos en columna Num.Serie (formato original exacto)
            if num_serie_str and REGEX_FECHA_EN_SERIE.search(num_serie_str):
                filas_desalineadas.append(idx)
                continue
            
            # Criterio 2: monto sin símbolo en columna Fec.Cap (formato original exacto)
            if fec_cap_str and REGEX_MONEDA_EN_FECHA.search(fec_cap_str):
                filas_desalineadas.append(idx)
                continue
        
        return filas_desalineadas
    
    def _apply_misalignment_correction(self, df: pd.DataFrame, filas_desalineadas: list) -> pd.DataFrame:
        """
        Aplica la corrección de desalineamiento desplazando los datos hacia la derecha.
        
        Lógica de corrección (basada en excel_cleaner.py original):
        - Cuando Num.Inv está vacío, los datos se desplazan hacia la izquierda
        - Para corregir, movemos los datos hacia la derecha:
          * Adquisicion ← Fec.Cap (valor monetario que estaba mal ubicado)
          * Fec.Cap ← Num.Serie (fecha que estaba mal ubicada)  
          * Num.Serie ← Num.Inv (número de serie que estaba mal ubicado)
          * Num.Inv ← pd.NA (se establece como vacío/nulo)
        
        Args:
            df: DataFrame a corregir
            filas_desalineadas: Lista de índices de filas a corregir
            
        Returns:
            pd.DataFrame: DataFrame corregido
        """
        df_corrected = df.copy()
        
        for idx in filas_desalineadas:
            # Guardar valores originales antes de la corrección
            original_num_inv = df.at[idx, 'Num.Inv']
            original_num_serie = df.at[idx, 'Num.Serie']
            original_fec_cap = df.at[idx, 'Fec.Cap']
            
            # Aplicar el desplazamiento de corrección (mover hacia la derecha):
            # 1. El valor monetario (que estaba en Fec.Cap) va a Adquisicion
            df_corrected.at[idx, 'Adquisicion'] = original_fec_cap
            
            # 2. La fecha (que estaba en Num.Serie) va a Fec.Cap
            df_corrected.at[idx, 'Fec.Cap'] = original_num_serie
            
            # 3. El número de serie (que estaba en Num.Inv) va a Num.Serie
            df_corrected.at[idx, 'Num.Serie'] = original_num_inv
            
            # 4. Num.Inv se establece como vacío (era la causa del desalineamiento)
            df_corrected.at[idx, 'Num.Inv'] = pd.NA
        
        return df_corrected
    
    def _final_cleanup(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Aplica la limpieza final de espacios en todas las celdas de tipo string.
        
        Args:
            df: DataFrame a limpiar
            
        Returns:
            pd.DataFrame: DataFrame limpio
        """
        df_limpio = df.copy()
        
        # Aplicar strip a todas las celdas de tipo string
        for column in df_limpio.columns:
            df_limpio[column] = df_limpio[column].apply(
                lambda x: x.strip() if isinstance(x, str) else x
            )
        
        return df_limpio
    
    def _filter_computer_equipment(self, df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
        """
        Filtra el DataFrame para conservar únicamente:
        1. TODAS las filas de headers R.P.E. (ej: "R.P.E 85055 JESUS ENRIQUE BASURTO GONGORA")
        2. TODAS las filas de subtotales (ej: "Total por : R.P.E : 85055 : ...")
        3. Solo equipos de cómputo que tengan números de serie válidos según reglas específicas
        
        Reglas para números de serie de equipos de cómputo:
        - EMPIEZA con: MJ0D, 5CD033, MXL21
        - O TERMINA con: DL3
        
        Args:
            df: DataFrame limpio a filtrar
            
        Returns:
            tuple: (DataFrame filtrado, estadísticas del filtrado)
        """
        filas_originales = len(df)
        print(f"📊 [DEBUG] Iniciando filtrado de equipos de cómputo...")
        print(f"📊 [DEBUG] Filas originales: {filas_originales}")
        
        # Lista para conservar filas válidas
        filas_a_conservar = []
        
        # Contadores para estadísticas
        headers_rpe_conservados = 0
        totales_conservados = 0
        equipos_computo_conservados = 0
        otras_filas_eliminadas = 0
        
        for idx, fila in df.iterrows():
            div_value = str(fila['Div']).strip() if pd.notna(fila['Div']) else ""
            num_serie = str(fila['Num.Serie']).strip() if pd.notna(fila['Num.Serie']) else ""
            
            # Limpiar valores "nan" de pandas
            if div_value.lower() == 'nan':
                div_value = ""
            if num_serie.lower() == 'nan':
                num_serie = ""
            
            # REGLA 1: CONSERVAR SIEMPRE headers de R.P.E.
            if div_value.startswith('R.P.E '):
                filas_a_conservar.append(fila)
                headers_rpe_conservados += 1
                print(f"✅ [DEBUG] Header R.P.E. conservado: {div_value}")
                continue
            
            # REGLA 2: CONSERVAR SIEMPRE líneas de "Total por"
            if div_value.startswith('Total por'):
                filas_a_conservar.append(fila)
                totales_conservados += 1
                print(f"✅ [DEBUG] Total conservado: {div_value[:50]}...")
                continue
            
            # REGLA 3: FILTRAR equipos por número de serie
            if self._es_equipo_computo_valido(num_serie):
                filas_a_conservar.append(fila)
                equipos_computo_conservados += 1
                print(f"✅ [DEBUG] Equipo de cómputo conservado: {num_serie}")
                continue
            
            # REGLA 4: ELIMINAR todo lo demás
            otras_filas_eliminadas += 1
            print(f"❌ [DEBUG] Fila eliminada - Div: '{div_value[:30]}', Serie: '{num_serie}'")
        
        # Crear DataFrame final
        if filas_a_conservar:
            df_filtrado = pd.DataFrame(filas_a_conservar).reset_index(drop=True)
        else:
            df_filtrado = pd.DataFrame(columns=df.columns)
        
        # Estadísticas finales
        filas_conservadas = len(df_filtrado)
        filas_eliminadas = filas_originales - filas_conservadas
        
        stats = {
            'conservadas': filas_conservadas,
            'eliminadas': filas_eliminadas,
            'headers_rpe': headers_rpe_conservados,
            'totales': totales_conservados,
            'equipos_computo': equipos_computo_conservados,
            'otras_eliminadas': otras_filas_eliminadas
        }
        
        print(f"📊 [DEBUG] === ESTADÍSTICAS FINALES ===")
        print(f"📊 [DEBUG] Headers R.P.E. conservados: {headers_rpe_conservados}")
        print(f"📊 [DEBUG] Totales conservados: {totales_conservados}")
        print(f"📊 [DEBUG] Equipos de cómputo conservados: {equipos_computo_conservados}")
        print(f"📊 [DEBUG] Otras filas eliminadas: {otras_filas_eliminadas}")
        print(f"📊 [DEBUG] Total conservadas: {filas_conservadas}")
        print(f"📊 [DEBUG] Total eliminadas: {filas_eliminadas}")
        
        return df_filtrado, stats
    
    def _es_equipo_computo_valido(self, num_serie: str) -> bool:
        """
        Verifica si un número de serie corresponde a un equipo de cómputo válido.
        
        Reglas específicas:
        - EMPIEZA con: MJ0D, 5CD033, MXL21
        - O TERMINA con: DL3
        
        Args:
            num_serie: Número de serie a verificar
            
        Returns:
            bool: True si es un equipo de cómputo válido
        """
        if not num_serie or num_serie.lower() in ['nan', 'sin serie']:
            return False
        
        # Normalizar: mayúsculas, sin espacios
        num_serie_norm = num_serie.upper().strip()
        
        # Verificar prefijos
        for prefix in SERIAL_PREFIXES:
            if num_serie_norm.startswith(prefix.upper()):
                print(f"🔍 [DEBUG] Serie válida por prefijo '{prefix}': {num_serie}")
                return True
        
        # Verificar sufijos
        for suffix in SERIAL_SUFFIXES:
            if num_serie_norm.endswith(suffix.upper()):
                print(f"🔍 [DEBUG] Serie válida por sufijo '{suffix}': {num_serie}")
                return True
        
        print(f"🔍 [DEBUG] Serie NO válida: {num_serie}")
        return False
    
    def _save_clean_file(self, df: pd.DataFrame, output_path: str) -> str:
        """
        Guarda el DataFrame limpio como archivo Excel con validaciones exhaustivas.
        
        Args:
            df: DataFrame limpio a guardar
            output_path: Ruta del archivo de salida
            
        Returns:
            str: Ruta donde finalmente se guardó el archivo (puede ser alternativa)
        """
        import os
        from pathlib import Path
        
        print(f"💾 [DEBUG] === INICIANDO GUARDADO DE ARCHIVO ===")
        print(f"📁 [DEBUG] Ruta completa: {output_path}")
        
        try:
            # VALIDACIÓN 1: Verificar DataFrame
            print(f"📊 [DEBUG] Validando DataFrame...")
            if df is None:
                raise ValueError("DataFrame es None")
            if df.empty:
                print(f"⚠️ [DEBUG] WARNING: DataFrame está vacío")
            print(f"✅ [DEBUG] DataFrame válido - Shape: {df.shape}")
            
            # VALIDACIÓN 2: Analizar ruta de archivo
            print(f"📁 [DEBUG] Analizando ruta de archivo...")
            output_file = Path(output_path)
            output_dir = output_file.parent
            output_name = output_file.name
            
            print(f"📂 [DEBUG] Directorio: {output_dir}")
            print(f"📄 [DEBUG] Nombre archivo: {output_name}")
            print(f"🔗 [DEBUG] Ruta absoluta: {output_file.absolute()}")
            
            # VALIDACIÓN 3: Verificar directorio existe
            print(f"📂 [DEBUG] Verificando directorio...")
            if not output_dir.exists():
                print(f"❌ [DEBUG] ERROR: Directorio no existe: {output_dir}")
                raise FileNotFoundError(f"Directorio no existe: {output_dir}")
            print(f"✅ [DEBUG] Directorio existe")
            
            # VALIDACIÓN 4: Verificar permisos de escritura en directorio
            print(f"🔐 [DEBUG] Verificando permisos de directorio...")
            if not os.access(output_dir, os.W_OK):
                print(f"❌ [DEBUG] ERROR: Sin permisos de escritura en directorio: {output_dir}")
                raise PermissionError(f"Sin permisos de escritura en directorio: {output_dir}")
            print(f"✅ [DEBUG] Permisos de directorio OK")
            
            # VALIDACIÓN 5: Verificar si archivo existe
            print(f"📄 [DEBUG] Verificando archivo existente...")
            if output_file.exists():
                print(f"⚠️ [DEBUG] WARNING: Archivo ya existe, se sobrescribirá")
                
                # Verificar si está en uso (típico cuando está abierto en Excel)
                try:
                    print(f"🔒 [DEBUG] Probando acceso al archivo existente...")
                    with open(output_path, 'a') as test_file:
                        pass  # Solo probar apertura
                    print(f"✅ [DEBUG] Archivo no está bloqueado")
                except PermissionError as pe:
                    print(f"❌ [DEBUG] ERROR: Archivo bloqueado (posiblemente abierto en Excel)")
                    print(f"❌ [DEBUG] Detalles: {pe}")
                    # NO lanzar excepción aquí, intentar ruta alternativa
                    raise PermissionError("ARCHIVO_BLOQUEADO")
            else:
                print(f"✅ [DEBUG] Archivo no existe, se creará nuevo")
            
            # VALIDACIÓN 6: Verificar extensión
            print(f"📝 [DEBUG] Verificando extensión...")
            if not output_name.lower().endswith('.xlsx'):
                print(f"⚠️ [DEBUG] WARNING: Extensión no es .xlsx: {output_name}")
            
            # GUARDADO PRINCIPAL
            print(f"💾 [DEBUG] === INICIANDO GUARDADO CON PANDAS ===")
            print(f"🐼 [DEBUG] Usando engine: openpyxl")
            print(f"📊 [DEBUG] Index=False (sin índices de fila)")
            
            # Intentar guardado con pandas
            df.to_excel(output_path, index=False, engine='openpyxl')
            
            # VERIFICACIÓN POST-GUARDADO
            print(f"✅ [DEBUG] Pandas guardado completado")
            print(f"🔍 [DEBUG] Verificando archivo guardado...")
            
            if output_file.exists():
                file_size = output_file.stat().st_size
                print(f"✅ [DEBUG] Archivo creado exitosamente")
                print(f"📏 [DEBUG] Tamaño: {file_size} bytes ({file_size/1024:.1f} KB)")
                print(f"🎉 [DEBUG] === GUARDADO COMPLETADO EXITOSAMENTE ===")
                return output_path  # Éxito en ruta original
            else:
                print(f"❌ [DEBUG] ERROR: Archivo no fue creado después del guardado")
                raise FileNotFoundError("Archivo no fue creado después del guardado")
            
        except PermissionError as pe:
            if str(pe) == "ARCHIVO_BLOQUEADO":
                print(f"❌ [DEBUG] ERROR DE PERMISOS: Archivo bloqueado")
            else:
                print(f"❌ [DEBUG] ERROR DE PERMISOS: {str(pe)}")
            
            print(f"💡 [DEBUG] SOLUCIÓN: Intentando ubicación alternativa")
            
            # INTENTAR RUTA ALTERNATIVA
            print(f"🔄 [DEBUG] Intentando guardar en ubicación alternativa...")
            try:
                alternative_path = self._generate_alternative_output_path(output_path)
                if alternative_path != output_path:
                    print(f"🔄 [DEBUG] Intentando guardar en: {alternative_path}")
                    
                    # Intentar guardado en ruta alternativa
                    df.to_excel(alternative_path, index=False, engine='openpyxl')
                    
                    # Verificar éxito
                    alt_file = Path(alternative_path)
                    if alt_file.exists():
                        file_size = alt_file.stat().st_size
                        print(f"✅ [DEBUG] ÉXITO: Guardado en ubicación alternativa")
                        print(f"📁 [DEBUG] Nueva ubicación: {alternative_path}")
                        print(f"📏 [DEBUG] Tamaño: {file_size} bytes ({file_size/1024:.1f} KB)")
                        print(f"🎉 [DEBUG] === GUARDADO ALTERNATIVO COMPLETADO ===")
                        
                        # RETORNAR ÉXITO con ruta alternativa
                        return f"ALTERNATIVO:{alternative_path}"
                    else:
                        print(f"❌ [DEBUG] Ruta alternativa también falló")
                        raise pe
                else:
                    print(f"❌ [DEBUG] No se pudo generar ruta alternativa")
                    raise pe
            except Exception as alt_error:
                print(f"❌ [DEBUG] Error en ruta alternativa: {alt_error}")
                raise pe
            
        except FileNotFoundError as fe:
            print(f"❌ [DEBUG] ERROR DE ARCHIVO NO ENCONTRADO:")
            print(f"❌ [DEBUG] Mensaje: {str(fe)}")
            print(f"❌ [DEBUG] Causa probable: Directorio no existe o ruta inválida")
            raise fe
            
        except Exception as e:
            print(f"❌ [DEBUG] ERROR INESPERADO EN GUARDADO:")
            print(f"❌ [DEBUG] Tipo: {type(e).__name__}")
            print(f"❌ [DEBUG] Mensaje: {str(e)}")
            print(f"❌ [DEBUG] DataFrame shape: {df.shape if df is not None else 'None'}")
            print(f"❌ [DEBUG] Output path: {output_path}")
            
            import traceback
            print(f"❌ [DEBUG] Traceback completo:")
            traceback.print_exc()
            raise e
    
    def _generate_alternative_output_path(self, original_path: str) -> str:
        """
        Genera una ruta de salida alternativa si la original falla.
        
        Args:
            original_path: Ruta original que falló
            
        Returns:
            str: Ruta alternativa en el escritorio o directorio del proyecto
        """
        import os
        from pathlib import Path
        
        print(f"🔄 [DEBUG] Generando ruta alternativa...")
        print(f"📁 [DEBUG] Ruta original: {original_path}")
        
        original_file = Path(original_path)
        
        # Opción 1: Escritorio del usuario
        try:
            desktop_path = Path.home() / "Desktop"
            if desktop_path.exists() and os.access(desktop_path, os.W_OK):
                alternative = desktop_path / original_file.name
                print(f"💻 [DEBUG] Opción escritorio: {alternative}")
                return str(alternative)
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando escritorio: {e}")
        
        # Opción 2: Directorio del proyecto
        try:
            project_dir = Path(__file__).parent
            if project_dir.exists() and os.access(project_dir, os.W_OK):
                alternative = project_dir / original_file.name
                print(f"📂 [DEBUG] Opción proyecto: {alternative}")
                return str(alternative)
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando directorio proyecto: {e}")
        
        # Opción 3: Directorio temporal del usuario
        try:
            import tempfile
            temp_dir = Path(tempfile.gettempdir())
            alternative = temp_dir / original_file.name
            print(f"📁 [DEBUG] Opción temporal: {alternative}")
            return str(alternative)
        except Exception as e:
            print(f"❌ [DEBUG] Error verificando directorio temporal: {e}")
        
        # Fallback: Misma ruta pero con timestamp
        try:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name_parts = original_file.stem, timestamp, original_file.suffix
            fallback_name = f"{name_parts[0]}_{name_parts[1]}{name_parts[2]}"
            alternative = original_file.parent / fallback_name
            print(f"⏰ [DEBUG] Opción fallback: {alternative}")
            return str(alternative)
        except Exception as e:
            print(f"❌ [DEBUG] Error generando fallback: {e}")
            return original_path 
    
    # =============================================================================
    # NUEVA FUNCIONALIDAD: PROCESO SECUENCIAL "LIMPIAR Y PULIR"
    # =============================================================================
    
    def process_clean_and_polish(
        self,
        input_file_path: str,
        progress_callback: Optional[Callable[[str], None]] = None,
        error_callback: Optional[Callable[[str], None]] = None
    ) -> tuple[str, Optional[str], dict]:
        """
        Proceso secuencial completo: Limpiar primero, luego preguntar si pulir.
        
        Args:
            input_file_path: Ruta del archivo Excel original
            progress_callback: Función para reportar progreso
            error_callback: Función para reportar errores
            
        Returns:
            tuple: (ruta_archivo_limpio, ruta_archivo_pulido_o_None, estadísticas)
        """
        try:
            # PASO 1: LIMPIEZA INICIAL
            if progress_callback:
                progress_callback(f"Iniciando limpieza del archivo: {Path(input_file_path).name}")
            
            # Generar ruta para archivo _limpio.xlsx
            limpio_path = self._generate_clean_file_path(input_file_path)
            
            # Realizar limpieza
            result_limpio = self.process_excel_file(
                input_file_path=input_file_path,
                output_file_path=limpio_path,
                processing_mode=MODO_LIMPIAR_COMPLETO,
                progress_callback=progress_callback,
                error_callback=error_callback
            )
            
            if not result_limpio:
                if error_callback:
                    error_callback("Error en la limpieza inicial del archivo")
                return "", None, {}
            
            # Determinar la ruta real del archivo limpio
            actual_limpio_path = result_limpio if isinstance(result_limpio, str) else limpio_path
            if actual_limpio_path.startswith("ALTERNATIVO:"):
                actual_limpio_path = actual_limpio_path.replace("ALTERNATIVO:", "")
            
            if progress_callback:
                progress_callback(f"Archivo limpiado y guardado en: {actual_limpio_path}")
            
            # Retornar solo el resultado de la limpieza
            # El pulido se manejará desde la GUI si el usuario lo solicita
            return actual_limpio_path, None, {'clean_completed': True}
            
        except Exception as e:
            if error_callback:
                error_callback(f"Error en el proceso de limpieza y pulido: {str(e)}")
            return "", None, {}
    
    def polish_clean_file(
        self,
        clean_file_path: str,
        progress_callback: Optional[Callable[[str], None]] = None,
        error_callback: Optional[Callable[[str], None]] = None
    ) -> tuple[str, dict]:
        """
        Proceso de pulido: toma un archivo _limpio.xlsx y genera un archivo _pulido.xlsx
        con solo equipos de cómputo e información de personas.
        
        Args:
            clean_file_path: Ruta del archivo _limpio.xlsx
            progress_callback: Función para reportar progreso
            error_callback: Función para reportar errores
            
        Returns:
            tuple: (ruta_archivo_pulido, estadísticas_del_pulido)
        """
        try:
            if progress_callback:
                progress_callback("Iniciando proceso de pulido...")
            
            # Validar archivo de entrada
            if not Path(clean_file_path).exists():
                raise FileNotFoundError(f"Archivo limpio no encontrado: {clean_file_path}")
            
            # Cargar el archivo limpio
            if progress_callback:
                progress_callback("Cargando archivo limpio...")
            
            df_limpio = pd.read_excel(clean_file_path, engine='openpyxl')
            
            if df_limpio.empty:
                raise ValueError("El archivo limpio está vacío")
            
            # Aplicar filtrado de equipos de cómputo
            if progress_callback:
                progress_callback("Aplicando filtrado de equipos de cómputo...")
            
            df_pulido, stats = self._filter_computer_equipment(df_limpio)
            
            # Generar ruta para archivo _pulido.xlsx
            pulido_path = self._generate_polished_file_path(clean_file_path)
            
            # Guardar archivo pulido
            if progress_callback:
                progress_callback("Guardando archivo pulido...")
            
            result_path = self._save_clean_file(df_pulido, pulido_path)
            
            # Determinar la ruta real del archivo pulido
            actual_pulido_path = result_path if isinstance(result_path, str) else pulido_path
            if actual_pulido_path.startswith("ALTERNATIVO:"):
                actual_pulido_path = actual_pulido_path.replace("ALTERNATIVO:", "")
            
            # Completar estadísticas
            stats.update({
                'filas_antes': len(df_limpio),
                'filas_despues': len(df_pulido),
                'archivo_origen': clean_file_path,
                'archivo_destino': actual_pulido_path
            })
            
            if progress_callback:
                progress_callback(f"Proceso de pulido completado. Filas antes: {stats['filas_antes']}, "
                                f"Filas después: {stats['filas_despues']}, "
                                f"Filas eliminadas: {stats['eliminadas']}")
            
            return actual_pulido_path, stats
            
        except Exception as e:
            if error_callback:
                error_callback(f"Error en el proceso de pulido: {str(e)}")
            return "", {}
    
    def _generate_clean_file_path(self, input_path: str) -> str:
        """
        Genera la ruta para el archivo _limpio.xlsx
        
        Args:
            input_path: Ruta del archivo original
            
        Returns:
            str: Ruta para el archivo _limpio.xlsx
        """
        input_file = Path(input_path)
        clean_name = f"{input_file.stem}_limpio.xlsx"
        return str(input_file.parent / clean_name)
    
    def _generate_polished_file_path(self, clean_file_path: str) -> str:
        """
        Genera la ruta para el archivo _pulido.xlsx basado en el archivo _limpio.xlsx
        
        Args:
            clean_file_path: Ruta del archivo _limpio.xlsx
            
        Returns:
            str: Ruta para el archivo _pulido.xlsx
        """
        clean_file = Path(clean_file_path)
        
        # Quitar "_limpio" del nombre y agregar "_pulido"
        if clean_file.stem.endswith('_limpio'):
            base_name = clean_file.stem[:-7]  # Quitar "_limpio"
        else:
            base_name = clean_file.stem
        
        polished_name = f"{base_name}_pulido.xlsx"
        return str(clean_file.parent / polished_name) 