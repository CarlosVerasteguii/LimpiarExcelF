# Herramienta de Limpieza de Excel - CFE

## Descripción

Herramienta independiente para procesar y limpiar archivos Excel "crudos", convirtiéndolos en datos estructurados y estandarizados. Esta aplicación fue separada del sistema "Generador Formatos Mantenimiento TI" para crear una solución especializada y modular.

## 📋 Características Principales

### 🔧 Procesamiento de Excel Avanzado
- **Lectura con codificación específica** (`cp1252`) para archivos CFE
- **Eliminación automática** de 9 líneas de encabezado basura
- **Selección inteligente** de columnas relevantes (1-12)
- **Renombrado automático** a estándares CFE

### ⚡ Corrección de Desalineamientos
- **Detección automática** de datos desplazados usando expresiones regulares
- **Corrección inteligente** cuando `Num.Inv` está vacío
- **Validación** de fechas y montos en columnas incorrectas
- **Redistribución** correcta de datos hacia las columnas apropiadas

### 🎯 **NUEVO: Modos de Procesamiento**
- **🔧 Limpiar (Completo):** Conserva todos los datos después de la limpieza
- **⚡ Limpiar y Pulir (Solo Equipos TI):** Filtra datos para conservar únicamente:
  - Equipos de cómputo (Laptops y PCs) identificados por número de serie
  - Información de personas (líneas R.P.E. y totales)
  - **Resultado:** Archivos 80-90% más pequeños y optimizados para mantenimiento TI

### 💎 Interfaz Profesional CFE
- **Diseño corporativo** con colores oficiales CFE
- **Tipografía consistente** (Noto Sans con fallbacks)
- **Componentes estilizados** (botones, formularios, progress bars)
- **Experiencia de usuario** intuitiva y eficiente

## Estructura del Proyecto

```
LimpiarExcelF/
├── main.py                 # Punto de entrada principal
├── constants.py            # Constantes de configuración
├── excel_processor.py      # Lógica de procesamiento de Excel
├── gui_main_window.py      # Interfaz gráfica principal
├── test_filtrado_equipos.py   # Pruebas para filtrado de equipos de cómputo
└── requirements.txt        # Dependencias del proyecto
```

## Requisitos del Sistema

- **Python**: 3.8 o superior
- **Sistema Operativo**: Windows, macOS, o Linux
- **Memoria RAM**: Mínimo 512 MB disponible
- **Espacio en Disco**: 50 MB para la aplicación y dependencias

## Instalación

### 1. Clonar o Descargar el Proyecto

```bash
# Si tienes git instalado
git clone <repositorio-url>
cd LimpiarExcelF

# O descargar y extraer el archivo ZIP
```

### 2. Instalar Dependencias

```bash
# Instalar dependencias usando requirements.txt (recomendado)
pip install -r requirements.txt

# O instalar manualmente
pip install pandas openpyxl PyQt6
```

### 3. Verificar Instalación

```bash
python main.py
```

## Uso de la Aplicación

### Inicio Rápido

1. **Ejecutar la aplicación**:
   ```bash
   python main.py
   ```

2. **Seleccionar archivo de entrada**:
   - Hacer clic en "Examinar..." en la sección "Archivo de Entrada"
   - Seleccionar el archivo Excel crudo (.xls)

3. **Configurar archivo de salida** (opcional):
   - La aplicación generará automáticamente un nombre de archivo de salida
   - Opcionalmente, hacer clic en "Cambiar..." para especificar una ruta diferente

4. **Procesar el archivo**:
   - Hacer clic en "Procesar Archivo"
   - Monitorear el progreso en la sección "Procesamiento"
   - Revisar los mensajes en la sección "Estado"

### Características de la Interfaz

- **Archivo de Entrada**: Selección del archivo Excel crudo a procesar
- **Archivo de Salida**: Configuración automática o manual del archivo de destino
- **Procesamiento**: Barra de progreso y estado actual del procesamiento
- **Estado**: Log detallado de todas las operaciones
- **Botones de Control**:
  - `Procesar Archivo`: Inicia el procesamiento
  - `Cancelar`: Detiene el procesamiento actual
  - `Limpiar`: Reinicia el formulario

## Especificaciones Técnicas

### Formato de Archivo de Entrada

El archivo de entrada debe cumplir con las siguientes características:
- **Extensión**: `.xls` (aunque en realidad es texto delimitado por tabulaciones)
- **Codificación**: `cp1252`
- **Estructura**: Las primeras 9 líneas son encabezados que se ignoran
- **Columnas**: 12 columnas de datos esperadas

### Columnas Procesadas

| Índice | Nombre de Columna | Descripción |
|--------|-------------------|-------------|
| 1 | Div | División |
| 2 | Cen.Costo | Centro de Costo |
| 3 | Clase | Clase |
| 4 | Sub1 | Subcategoría 1 |
| 5 | RPE | RPE |
| 6 | No.Activo | Número de Activo |
| 7 | Sub2 | Subcategoría 2 |
| 8 | Descripcion | Descripción |
| 9 | Num.Inv | Número de Inventario |
| 10 | Num.Serie | Número de Serie |
| 11 | Fec.Cap | Fecha de Captura |
| 12 | Adquisicion | Adquisición |

### Formato de Archivo de Salida

- **Extensión**: `.xlsx`
- **Estructura**: Excel estándar con las columnas limpias y estructuradas
- **Compatibilidad**: Idéntica al output del `excel_cleaner.py` original

## Arquitectura del Software

### Principios de Diseño

- **Separación de Responsabilidades**: La lógica de negocio está separada de la presentación
- **Modularidad**: Cada componente tiene una responsabilidad específica
- **Extensibilidad**: Fácil agregar nuevas funcionalidades
- **Mantenibilidad**: Código bien documentado y estructurado

### Componentes Principales

1. **`constants.py`**: Centraliza todas las constantes de configuración
2. **`excel_processor.py`**: Contiene toda la lógica de procesamiento
3. **`gui_main_window.py`**: Maneja la interfaz de usuario
4. **`main.py`**: Punto de entrada y verificación de dependencias

## Desarrollo y Contribución

### Estructura de Desarrollo

```python
# Para agregar nueva funcionalidad de procesamiento
class ExcelProcessor:
    def _process_file_internal(self, ...):
        # Implementar lógica aquí
        pass

# Para modificar la interfaz
class ExcelCleanerMainWindow:
    def _create_new_section(self, layout):
        # Agregar nuevos elementos de UI
        pass
```

### Convenciones de Código

- **PEP 8**: Seguir las convenciones de estilo de Python
- **Type Hints**: Usar anotaciones de tipo en todas las funciones
- **Docstrings**: Documentar todas las clases y métodos públicos
- **Nombres Descriptivos**: Variables y funciones con nombres claros

## Compatibilidad

Esta herramienta está diseñada para ser **100% compatible** con la salida del módulo `excel_cleaner.py` original. Esto garantiza que:

- Los archivos procesados pueden ser consumidos directamente por aplicaciones web existentes
- No se requieren cambios en sistemas downstream
- La migración es transparente para los usuarios finales

## Solución de Problemas

### Errores Comunes

1. **Error de dependencias**:
   ```
   ModuleNotFoundError: No module named 'pandas'
   ```
   **Solución**: Instalar dependencias con `pip install -r requirements.txt`

2. **Error de codificación**:
   ```
   UnicodeDecodeError: 'utf-8' codec can't decode
   ```
   **Solución**: Verificar que el archivo use codificación `cp1252`

3. **Error de archivo no encontrado**:
   ```
   FileNotFoundError: No such file or directory
   ```
   **Solución**: Verificar que la ruta del archivo sea correcta

### Logs y Depuración

- Los mensajes de estado se muestran en tiempo real en la sección "Estado"
- Los errores se reportan tanto en la interfaz como en la consola
- Para depuración avanzada, revisar los mensajes en la terminal

## Licencia

Este proyecto es propiedad de CFE (Comisión Federal de Electricidad) y está destinado para uso interno.

## Contacto y Soporte

Para soporte técnico o reportar problemas, contactar al equipo de desarrollo CFE.

---

**Versión**: 1.0.0  
**Última actualización**: 2025  
**Autor**: Equipo de Desarrollo CFE 

## 🎯 Modos de Procesamiento

### Modo: 🔧 Limpiar (Completo)
**Comportamiento estándar** que aplica toda la lógica de limpieza manteniendo todos los datos:
- ✅ Limpieza de encabezados y formato
- ✅ Corrección de desalineamientos  
- ✅ Conserva todos los activos (mobiliario, herramientas, equipos, etc.)
- 📊 **Uso:** Inventarios generales, primera revisión de archivos

### Modo: ⚡ Limpiar y Pulir (Solo Equipos TI)
**Procesamiento optimizado** que incluye filtrado inteligente de datos:
- ✅ Toda la limpieza del modo completo
- ⚡ **Filtrado por número de serie** para equipos de cómputo
- 👥 **Conserva información de personas** (R.P.E. y totales)
- 🗑️ **Elimina activos irrelevantes** (mobiliario, herramientas, etc.)
- 📊 **Resultado:** Archivos 80-90% más pequeños y búsquedas 5-10x más rápidas

#### Equipos de Cómputo Identificados:
```
Prefijos: MJ0D, 5CD033, MXL21, CND, FVFZ, C02, 2UA, MXQD, BXLM
Sufijos:  DL3
Ejemplos: MJ0D123456 (Dell), 5CD033ABC (HP), LAPTOP123DL3 (PC Dell)
```

#### Cuándo usar cada modo:
- **🔧 Completo:** Inventarios generales, primera vez procesando un archivo
- **⚡ Pulir:** Archivos para aplicación web de mantenimiento TI, optimización de rendimiento 