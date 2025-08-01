# 🚀 GUÍA COMPLETA DE USO - HERRAMIENTA DE LIMPIEZA DE EXCEL CFE

## 📋 **TABLA DE CONTENIDOS**

1. [Configuración Inicial (Solo una vez)](#configuración-inicial)
2. [Ejecución Diaria (Método Rápido)](#ejecución-diaria)
3. [Ejecución Manual (Método Detallado)](#ejecución-manual)
4. [Uso de la Aplicación](#uso-de-la-aplicación)
5. [Resolución de Problemas](#resolución-de-problemas)
6. [Características Avanzadas](#características-avanzadas)

---

## 🔧 **CONFIGURACIÓN INICIAL** 
### *(Solo necesitas hacer esto UNA VEZ)*

### **Opción A: Configuración Automática ✅ RECOMENDADA**

**SOLO HACER DOBLE CLIC EN:** `EJECUTAR_APLICACION.bat`

¡Eso es todo! El script configurará todo automáticamente.

---

### **Opción B: Configuración Manual (Para Desarrolladores)**

#### **PASO 1: Abrir Terminal**
1. Presiona `Windows + R`
2. Escribe `cmd` o `powershell`
3. Presiona `Enter`
4. Navega a la carpeta del proyecto:
   ```cmd
   cd "C:\Users\carlo\OneDrive\Documentos\Coding2025\CFE\LimpiarExcelF"
   ```

#### **PASO 2: Crear Entorno Virtual**
```cmd
python -m venv excel_cleaner_env
```
**¿Qué hace esto?** Crea un ambiente aislado para las dependencias de Python.

#### **PASO 3: Activar Entorno Virtual**
```cmd
excel_cleaner_env\Scripts\activate
```
**Verás:** `(excel_cleaner_env)` al inicio de tu línea de comando.

#### **PASO 4: Actualizar pip**
```cmd
python -m pip install --upgrade pip
```

#### **PASO 5: Instalar Dependencias**
```cmd
pip install -r requirements.txt
```
**Se instalarán:**
- `pandas` - Para procesamiento de datos
- `openpyxl` - Para archivos Excel
- `PyQt6` - Para la interfaz gráfica

#### **PASO 6: Verificar Instalación**
```cmd
python test_structure.py
```
**Deberías ver:** "✅ TODAS LAS PRUEBAS PASARON"

---

## ⚡ **EJECUCIÓN DIARIA**
### *(Después de la configuración inicial)*

### **Método 1: Doble Clic ✅ MÁS FÁCIL**

**SIMPLEMENTE HAZ DOBLE CLIC EN:**
- `EJECUTAR_APLICACION.bat` ← **RECOMENDADO**

**O en:**
- `activar_entorno.bat` ← Alternativo

---

### **Método 2: Desde Terminal**

1. **Abrir Terminal:**
   - `Windows + R` → `cmd` → `Enter`

2. **Navegar a la carpeta:**
   ```cmd
   cd "C:\Users\carlo\OneDrive\Documentos\Coding2025\CFE\LimpiarExcelF"
   ```

3. **Activar entorno:**
   ```cmd
   excel_cleaner_env\Scripts\activate
   ```

4. **Ejecutar aplicación:**
   ```cmd
   python main.py
   ```

---

## 🎯 **USO DE LA APLICACIÓN**

### **PASO 1: Preparar tu Archivo Excel**
- ✅ Debe ser archivo `.xls` (formato antiguo)
- ✅ Debe tener la estructura CFE con 9 líneas de encabezado
- ✅ Debe estar codificado en `cp1252`

### **PASO 2: Abrir la Aplicación**
1. **Ejecuta usando cualquier método anterior**
2. **Se abrirá una ventana con estilo CFE (verde)**

### **PASO 3: Seleccionar Archivo de Entrada**
1. **Clic en "Examinar..."** (botón gris)
2. **Navega hasta tu archivo .xls**
3. **Selecciona el archivo**
4. **Clic en "Abrir"**

**✅ La aplicación generará automáticamente el nombre del archivo de salida**

### **PASO 4: (Opcional) Cambiar Destino**
- Si quieres cambiar dónde se guarda el archivo:
  1. **Clic en "Cambiar..."**
  2. **Elige nueva ubicación y nombre**
  3. **Clic en "Guardar"**

### **PASO 5: Procesar Archivo**
1. **Clic en "🚀 Procesar Archivo"** (botón VERDE grande)
2. **Verás el progreso en tiempo real:**
   - "Leyendo archivo crudo..."
   - "Analizando estructura de datos..."
   - "Seleccionando y organizando columnas..."
   - "Corrigiendo desalineamientos de datos..."
   - "Aplicando limpieza final..."
   - "Guardando archivo procesado..."

### **PASO 6: ¡Listo!**
- **Mensaje de éxito:** "🎉 Archivo procesado exitosamente"
- **Archivo limpio guardado** con sufijo `_limpio.xlsx`

---

## 🔍 **EJEMPLO PRÁCTICO COMPLETO**

### **Archivo de Entrada: `datos_equipos.xls`**
```
Línea de encabezado 1
Línea de encabezado 2
...
Línea de encabezado 9
Datos reales aquí...
```

### **Resultado: `datos_equipos_limpio.xlsx`**
- ✅ **9 líneas de encabezado eliminadas**
- ✅ **12 columnas CFE seleccionadas y renombradas**
- ✅ **Desalineamientos corregidos automáticamente**
- ✅ **Espacios en blanco limpiados**
- ✅ **Listo para usar en aplicación web CFE**

---

## 🛠️ **RESOLUCIÓN DE PROBLEMAS**

### **❌ Error: "ModuleNotFoundError: No module named 'pandas'"**
**Solución:**
```cmd
excel_cleaner_env\Scripts\activate
pip install -r requirements.txt
```

### **❌ Error: "No se puede abrir el archivo"**
**Posibles causas:**
- El archivo está abierto en Excel → **Ciérralo**
- No tienes permisos → **Ejecuta como administrador**
- Archivo corrupto → **Verifica el archivo**

### **❌ Error: "UnicodeDecodeError"**
**Causa:** Codificación incorrecta del archivo
**Solución:** Asegúrate de que el archivo esté en codificación `cp1252`

### **❌ Error: "El archivo no tiene suficientes columnas"**
**Causa:** Estructura de archivo incorrecta
**Verificar:**
- Debe tener al menos 13 columnas (0-12)
- Separadas por tabulaciones
- Con 9 líneas de encabezado

### **❌ La aplicación no inicia**
**Soluciones:**
1. **Verificar Python:**
   ```cmd
   python --version
   ```
   Debe ser Python 3.8 o superior

2. **Reinstalar dependencias:**
   ```cmd
   excel_cleaner_env\Scripts\activate
   pip uninstall PyQt6 pandas openpyxl
   pip install -r requirements.txt
   ```

3. **Recrear entorno virtual:**
   ```cmd
   rmdir /s excel_cleaner_env
   python -m venv excel_cleaner_env
   excel_cleaner_env\Scripts\activate
   pip install -r requirements.txt
   ```

---

## 🚀 **CARACTERÍSTICAS AVANZADAS**

### **🔧 Procesamiento por Lotes**
Actualmente la aplicación procesa un archivo a la vez. Para múltiples archivos:
1. Procesa cada archivo individualmente
2. Los archivos se guardan automáticamente con `_limpio.xlsx`

### **📊 Validación de Datos**
La aplicación incluye:
- ✅ **Detección automática de desalineamientos**
- ✅ **Corrección de fechas mal ubicadas**
- ✅ **Corrección de montos mal ubicados**
- ✅ **Limpieza de espacios extra**

### **🎨 Personalización de Estilos**
Los colores CFE están en `constants.py`:
```python
CFE_VERDE_PRIMARIO = "#008E60"
CFE_VERDE_CLARO = "#00A575"
# etc...
```

### **🧪 Modo de Prueba**
Para probar sin archivos reales:
```cmd
python test_processing.py
```

---

## 📞 **SOPORTE TÉCNICO**

### **Para Usuarios Finales:**
1. **Revisa esta guía completa**
2. **Verifica los requisitos del archivo**
3. **Contacta al administrador del sistema**

### **Para Desarrolladores:**
1. **Revisa los logs en la consola**
2. **Ejecuta las pruebas: `python test_structure.py`**
3. **Verifica la estructura del archivo de entrada**
4. **Consulta el código en `excel_processor.py`**

---

## 🏆 **VERIFICACIÓN DE ÉXITO**

### **✅ La aplicación funciona correctamente si:**
- Se abre la ventana con colores verdes CFE
- Puedes seleccionar archivos .xls
- El procesamiento muestra progreso en tiempo real
- Se genera un archivo .xlsx limpio
- El archivo es compatible con la aplicación web CFE

### **📊 Estructura del Archivo de Salida:**
```
Columnas (12 total):
1. Div
2. Cen.Costo  
3. Clase
4. Sub1
5. RPE
6. No.Activo
7. Sub2
8. Descripcion
9. Num.Inv
10. Num.Serie
11. Fec.Cap
12. Adquisicion
```

---

## 📝 **NOTAS IMPORTANTES**

1. **⚠️ SIEMPRE activa el entorno virtual antes de usar**
2. **💾 Los archivos originales NO se modifican**
3. **🔒 La aplicación es segura - no envía datos externos**
4. **🔄 Compatible 100% con el sistema CFE existente**
5. **🎯 Optimizada para archivos del formato CFE específico**

---

### 🎉 **¡LISTO PARA USAR!**

**Tu Herramienta de Limpieza de Excel CFE está completamente configurada y lista para uso en producción.** 