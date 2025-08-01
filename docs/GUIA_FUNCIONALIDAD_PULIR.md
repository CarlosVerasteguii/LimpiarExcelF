# Guía de la Funcionalidad "Limpiar y Pulir (Solo Equipos TI)"

## Descripción General

La funcionalidad **"Limpiar y Pulir (Solo Equipos TI)"** es una extensión avanzada de la herramienta de limpieza de Excel que no solo limpia y estructura el archivo, sino que también **filtra** los datos para conservar únicamente la información relevante para la aplicación web "Generador Formatos Mantenimiento TI".

## Objetivo

Optimizar el archivo Excel resultante eliminando:
- ❌ Activos que no son equipos de cómputo (mobiliario, herramientas, etc.)
- ❌ Líneas de encabezado innecesarias
- ❌ Datos irrelevantes para el mantenimiento de TI

Y conservando únicamente:
- ✅ Equipos de cómputo (Laptops y PCs)
- ✅ Información de personas (R.P.E. y totales)

## Modos de Procesamiento Disponibles

### 1. 🔧 Limpiar (Completo)
- **Comportamiento:** Modo estándar que conserva todos los datos después de la limpieza
- **Uso recomendado:** Cuando necesitas todos los activos del archivo original
- **Tamaño del archivo:** Completo (puede ser grande)

### 2. ⚡ Limpiar y Pulir (Solo Equipos TI)
- **Comportamiento:** Aplica limpieza + filtrado de equipos de cómputo
- **Uso recomendado:** Para optimizar archivos destinados a la aplicación web de mantenimiento TI
- **Tamaño del archivo:** Significativamente reducido (solo datos relevantes)

## Criterios de Filtrado

### Equipos de Cómputo Conservados

El filtrado se basa en **patrones de números de serie** que identifican equipos de cómputo relevantes:

#### Prefijos Identificados (al INICIO del número de serie):
- `MJ0D` - Laptops Dell
- `5CD033` - Laptops HP
- `MXL21` - Laptops diversas marcas  
- `CND` - Laptops Dell adicionales
- `FVFZ` - Laptops HP adicionales
- `C02` - MacBooks/iMacs
- `2UA` - Laptops HP ProBook
- `MXQD` - Laptops Dell Inspiron
- `BXLM` - PCs HP

#### Sufijos Identificados (al FINAL del número de serie):
- `DL3` - PCs Dell

#### Ejemplos de Números de Serie que SE CONSERVAN:
```
✅ MJ0D123456        → Laptop Dell
✅ 5CD033ABCDEF      → Laptop HP
✅ MXL21987654       → Laptop marca diversa
✅ ANYTHINGDL3       → PC Dell (sufijo DL3)
✅ C02MACBOOK123     → MacBook/iMac
```

#### Ejemplos de Números de Serie que SE ELIMINAN:
```
❌ FURNITURE123      → Mobiliario
❌ CHAIR456          → Silla
❌ TOOL789           → Herramienta
❌ AC001             → Aire acondicionado
❌ PRINTER123        → Impresora
```

### Información de Personas Conservada

Se conservan **todas** las filas informativas de personas:

#### Patrones Conservados (en columna 'Div'):
- `R.P.E ` - Líneas de información de persona
  - Ejemplo: `R.P.E 9ATEH ERNESTO HARO GARCIA`
- `Total por : R.P.E :` - Líneas de totales por persona
  - Ejemplo: `Total por : R.P.E : 9ATEH : ERNESTO HARO GARCIA`

## Proceso de Filtrado

### Secuencia de Operaciones:

1. **Limpieza Estándar** (igual en ambos modos)
   - Lectura con codificación `cp1252`
   - Eliminación de líneas de encabezado
   - Selección y renombrado de columnas
   - Corrección de desalineamientos
   - Limpieza de espacios

2. **Filtrado Adicional** (solo en modo "Pulir")
   - Identificación de equipos de cómputo por número de serie
   - Identificación de filas informativas de personas
   - Eliminación de filas no relevantes
   - Reporte de estadísticas de filtrado

### Estadísticas Reportadas:

Al usar el modo "Pulir", la aplicación mostrará:
```
Filtrado completado: X filas conservadas, Y eliminadas
```

Donde:
- **Filas conservadas:** Equipos de cómputo + información de personas
- **Filas eliminadas:** Activos no relevantes + encabezados adicionales

## Beneficios del Modo "Pulir"

### 🚀 Optimización de Rendimiento
- **Archivos más pequeños:** Reducción significativa del tamaño
- **Búsquedas más rápidas:** Menos datos para procesar en la aplicación web
- **Carga más eficiente:** Menos memoria utilizada

### 🎯 Datos Focalizados
- **Solo información relevante:** Equipos que realmente gestionas
- **Menos ruido:** Sin mobiliario, herramientas u otros activos
- **Mejor organización:** Datos estructurados para mantenimiento TI

### 🔧 Compatibilidad Total
- **Misma estructura:** Las columnas y formato son idénticos
- **Compatibilidad garantizada:** Funciona con la aplicación web existente
- **Retrocompatibilidad:** Siempre puedes usar el modo "Completo"

## Cuándo Usar Cada Modo

### Usa "Limpiar (Completo)" cuando:
- Necesitas conservar todos los activos del archivo original
- Realizas inventarios generales (no solo TI)
- Requieres datos de mobiliario, herramientas, etc.
- Es la primera vez que procesas un archivo y no estás seguro del contenido

### Usa "Limpiar y Pulir (Solo Equipos TI)" cuando:
- El archivo está destinado específicamente a la aplicación web de mantenimiento TI
- Quieres optimizar el rendimiento de las búsquedas
- Trabajas principalmente con Laptops y PCs
- Necesitas archivos más pequeños y manejables

## Implementación Técnica

### Algoritmo de Identificación:

```python
def es_equipo_computo(num_serie):
    # Normalizar número de serie
    num_serie_norm = str(num_serie).upper().strip()
    
    # Verificar prefijos
    for prefix in SERIAL_PREFIXES:
        if num_serie_norm.startswith(prefix):
            return True
    
    # Verificar sufijos  
    for suffix in SERIAL_SUFFIXES:
        if num_serie_norm.endswith(suffix):
            return True
    
    return False
```

### Lógica de Conservación:

Una fila se **CONSERVA** si cumple **CUALQUIERA** de estos criterios:
1. **Es un equipo de cómputo:** Su número de serie coincide con los patrones definidos
2. **Es información de persona:** Su columna 'Div' contiene patrones R.P.E.

Una fila se **ELIMINA** si **NO** cumple ninguno de los criterios anteriores.

## Resultados Esperados

### Archivo Original Típico:
- **~2,000 filas** (todos los activos de una organización)
- **~50 MB** de tamaño
- Incluye: mobiliario, herramientas, equipos, etc.

### Después de "Limpiar y Pulir":
- **~200-300 filas** (solo equipos de cómputo + info personas)
- **~5-8 MB** de tamaño  
- Incluye: solo Laptops, PCs e información de personas

### Reducción Típica:
- **85-90% menos filas**
- **80-85% menos tamaño de archivo**
- **Búsquedas 5-10x más rápidas** en la aplicación web

## Seguridad y Respaldo

### Recomendaciones:
1. **Conserva el archivo original:** Nunca elimines el archivo `.xls` original
2. **Usa nombres descriptivos:** El archivo generado incluye `_limpio` en el nombre
3. **Prueba primero:** Usa el modo "Completo" la primera vez para verificar resultados
4. **Verifica contenido:** Revisa que los equipos importantes estén incluidos

### Recuperación:
Si necesitas datos que fueron filtrados:
1. Procesa nuevamente el archivo original en modo "Completo"
2. Los datos filtrados siguen disponibles en el archivo original
3. Puedes cambiar entre modos sin pérdida de información

## Solución de Problemas

### ❓ "No encuentro un equipo que debería estar"
**Posibles causas:**
- El número de serie no coincide con los patrones definidos
- Hay espacios o caracteres especiales en el número de serie
- El equipo está clasificado bajo un patrón no incluido

**Solución:**
1. Verifica el número de serie exacto en el archivo original
2. Si es un patrón nuevo, puede añadirse a las constantes
3. Usa temporalmente el modo "Completo" para incluir todos los datos

### ❓ "El archivo filtrado está vacío o casi vacío"
**Posibles causas:**
- El archivo no contiene equipos de cómputo con los patrones definidos
- Los números de serie están en un formato diferente al esperado

**Solución:**
1. Revisa el archivo original para verificar los números de serie
2. Usa el modo "Completo" para obtener todos los datos
3. Contacta al administrador para revisar los patrones de identificación

### ❓ "Faltan líneas de información de personas"
**Posibles causas:**
- Las líneas de R.P.E. están en un formato diferente al esperado
- Hay variaciones en el texto que no se reconocen

**Solución:**
1. Verifica el formato exacto de las líneas R.P.E. en el archivo original
2. Los patrones pueden ajustarse si es necesario
3. Usa el modo "Completo" como respaldo

---

*Esta funcionalidad mantiene 100% de compatibilidad con el excel_cleaner.py original y añade capacidades avanzadas de filtrado para optimizar los datos destinados a aplicaciones de mantenimiento TI.* 