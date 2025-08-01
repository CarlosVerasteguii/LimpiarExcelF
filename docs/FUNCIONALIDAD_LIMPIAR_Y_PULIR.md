# Funcionalidad "Limpiar y Pulir Excel" - CFE

## 📋 Descripción General

La nueva funcionalidad permite procesar archivos Excel de CFE con dos enfoques diferentes:

1. **LIMPIAR**: Proceso básico con opción de pulido
2. **LIMPIAR Y PULIR**: Proceso completo automático

## 🔧 Modo LIMPIAR

### ¿Qué hace?
- Procesa y estructura el archivo Excel completo
- Al finalizar, **pregunta automáticamente** si deseas pulir el archivo
- Te da la opción de elegir si quieres continuar con el pulido o no

### Flujo de trabajo:
1. Selecciona tu archivo Excel
2. Elige modo "LIMPIAR"
3. El sistema procesa el archivo completo
4. Se genera el archivo `[nombre]_limpio.xlsx`
5. **Aparece un diálogo preguntando**: "¿Deseas también pulir el archivo?"
   - ✨ **Sí, Pulir**: Continúa con el proceso de filtrado
   - ❌ **No, Solo Limpiar**: Termina aquí

### Resultado:
- **Solo limpieza**: `archivo_limpio.xlsx` (archivo completo estructurado)
- **Con pulido**: `archivo_limpio.xlsx` + `archivo_pulido.xlsx` (solo equipos de cómputo con subtotales por R.P.E.)

## ⚡ Modo LIMPIAR Y PULIR

### ¿Qué hace?
- Proceso **automático completo**
- Limpia el archivo y luego lo pule sin preguntar
- Ideal cuando sabes que necesitas ambos archivos

### Flujo de trabajo:
1. Selecciona tu archivo Excel
2. Elige modo "LIMPIAR Y PULIR"
3. El sistema hace todo automáticamente:
   - Paso 1: Limpieza completa
   - Paso 2: Pulido automático
4. Se generan ambos archivos

### Resultado:
- `archivo_limpio.xlsx` (archivo completo estructurado)
- `archivo_pulido.xlsx` (solo equipos de cómputo organizados por R.P.E. con subtotales)

## 🎯 ¿Qué hace el "Pulido"?

El proceso de pulido filtra el archivo limpio para conservar únicamente:

### Equipos de Cómputo Relevantes
Se conservan filas con números de serie que:
- **Comienzan con**: `MJ0D`, `5CD033`, `MXL21`, `CND`, `FVFZ`, `C02`, `2UA`, `MXQD`, `BXLM`
- **Terminan con**: `DL3`

**Ejemplos**:
- ✅ `MXL2162WD4` (laptop Dell)
- ✅ `5CD033HDBH` (laptop HP)
- ✅ `2TZYDL3` (PC Dell)
- ❌ `SIN SERIE` (no es equipo de cómputo)

### Información de Personas
Se conservan filas que:
- **Comienzan con**: `R.P.E ` (información de empleado)
- **Comienzan con**: `Total por : R.P.E :` (totales por empleado)

**Ejemplos**:
- ✅ `R.P.E 85055 JESUS ENRIQUE BASURTO GONGORA`
- ✅ `Total por : R.P.E : 85055 : JESUS ENRIQUE BASURTO GONGORA`

### Formato del Archivo Pulido
El archivo pulido se organiza de la siguiente manera:

```
Div	Cen.Costo	Clase	Sub1	RPE	No.Activo	Sub2	Descripcion	Num.Inv	Num.Serie	Fec.Cap	Adquisicion
R.P.E 85055 JESUS ENRIQUE BASURTO GONGORA											
D128	D4607	KB0530	EQ02	85055	000043066708	0000	COMPUTADORA DE ESCRITORIO HP PRODESK 600 G6	01268972	MXL2162WD4	31.07.2022	14,777.68
D128	D4607	MD0530	EQ04	85055	000045121482	0000	PORTATIL MCA HP MOD PROBOOK 440	01159374	5CD033HDBH	31.10.2020	10,997.26
Total por      : R.P.E        : 85055      : JESUS ENRIQUE BASURTO GONGORA					           2						    25,774.94
R.P.E 99936 GABRIEL NAVARRETE NAVARRO											
D134	D4860	MD0530	EQ04	99936	000045117076	0000	PORTATIL MCA HP MOD PROBOOK 440	01151002	5CD033HGK9	31.10.2020	10,997.26
Total por      : R.P.E        : 99936      : GABRIEL NAVARRETE NAVARRO					           1						    10,997.26
```

**Estructura**:
1. **Encabezado R.P.E.**: Línea con información del empleado
2. **Equipos**: Todas las filas de equipos asignados a ese R.P.E.
3. **Subtotal**: Línea con conteo total y suma de adquisición
4. **Repetir** para cada R.P.E. que tenga equipos

## 📊 Estadísticas del Pulido

Al completar el pulido, verás:
- **Filas originales**: Cantidad total en el archivo limpio
- **Filas conservadas**: Equipos de cómputo + información de personas + subtotales
- **Filas eliminadas**: Todo lo demás
- **Porcentaje de reducción**: Cuánto se redujo el archivo
- **Desglose**: Cuántos equipos de cómputo vs. info de personas

## 🗂️ Archivos Generados

### Estructura de nombres:
- **Archivo original**: `MARZO (2).XLS`
- **Archivo limpio**: `MARZO (2)_limpio.xlsx` (completo)
- **Archivo pulido**: `MARZO (2)_pulido.xlsx` (filtrado con subtotales)

### Tamaños típicos:
- **Archivo original**: ~2 MB (formato XLS crudo)
- **Archivo limpio**: ~1.1 MB (Excel estructurado)
- **Archivo pulido**: ~165 KB (solo equipos relevantes con subtotales)

## ✨ Ventajas de la Nueva Funcionalidad

1. **Flexibilidad**: Puedes elegir si necesitas solo limpieza o también pulido
2. **Eficiencia**: El modo automático hace todo de una vez
3. **Transparencia**: Ves estadísticas detalladas del proceso
4. **Seguridad**: Se conserva el archivo limpio completo
5. **Facilidad**: Pregunta automática en modo básico
6. **Organización**: El archivo pulido agrupa por R.P.E. con subtotales

## 🚀 Casos de Uso

### Usa LIMPIAR cuando:
- No estás seguro si necesitas el archivo filtrado
- Quieres revisar el archivo limpio antes de decidir
- Es tu primera vez procesando un tipo de archivo

### Usa LIMPIAR Y PULIR cuando:
- Sabes que necesitas ambos archivos
- Quieres el proceso más rápido
- Trabajas regularmente con estos datos
- Necesitas el reporte organizado por R.P.E. con subtotales

## 📝 Notas Técnicas

- ✅ Openpyxl actualizado a versión 3.1.5 (compatible con pandas)
- ✅ Manejo de archivos bloqueados con rutas alternativas
- ✅ Interfaz moderna con retroalimentación visual
- ✅ Proceso cancelable en cualquier momento
- ✅ Logging detallado para debugging
- ✅ Generación automática de subtotales por R.P.E.
- ✅ Formato compatible con análisis posterior 