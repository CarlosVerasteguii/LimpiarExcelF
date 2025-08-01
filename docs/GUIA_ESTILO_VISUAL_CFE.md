# Guía Detallada de Estilo Visual y Esencia de la Aplicación CFE

## 1. Introducción y Contexto de la Aplicación

**Nombre de la Aplicación:** Herramienta de Limpieza de Excel - CFE

**Propósito Principal:**
Esta aplicación de escritorio está diseñada para procesar y limpiar archivos Excel "crudos" provenientes de la Comisión Federal de Electricidad (CFE). Su función es transformar estos archivos, que a menudo contienen datos desestructurados o con formatos inconsistentes, en hojas de cálculo Excel (`.xlsx`) estandarizadas, limpias y listas para su uso en otros sistemas o para análisis.

**Funcionalidades Clave:**
*   Lectura de archivos `.xls` con codificación específica (`cp1252`).
*   Eliminación automática de encabezados no deseados.
*   Selección y renombrado de columnas según los estándares de CFE.
*   Corrección inteligente de datos desalineados.
*   Dos modos de procesamiento:
    *   **Limpiar (Completo):** Conserva todos los datos después de la limpieza.
    *   **Limpiar y Pulir (Solo Equipos TI):** Filtra para mantener únicamente equipos de cómputo (laptops, PCs) e información de personas, optimizando los archivos para tareas de mantenimiento de TI.
*   Interfaz gráfica de usuario (GUI) intuitiva y alineada con la identidad corporativa de CFE.

## 2. Filosofía de Diseño Visual

La interfaz de usuario de la "Herramienta de Limpieza de Excel - CFE" se adhiere a los siguientes principios:

*   **Profesionalismo y Coherencia Corporativa:** El diseño refleja la identidad visual de CFE, utilizando su paleta de colores y una tipografía consistente.
*   **Claridad y Legibilidad:** La información se presenta de forma organizada, con jerarquía visual clara y un alto contraste para facilitar la lectura.
*   **Funcionalidad sobre Decoración:** Cada elemento visual tiene un propósito y contribuye a una experiencia de usuario eficiente.
*   **Usabilidad Intuitiva:** La disposición de los controles y la información guía al usuario de manera natural a través del proceso.
*   **Consistencia:** Se aplican estilos uniformes a elementos similares en toda la aplicación.

## 3. Paleta de Colores Corporativa CFE

La aplicación utiliza una paleta de colores específica para mantener la coherencia con la marca CFE y asegurar una interfaz profesional y accesible.

| Color                       | Código Hex | Uso Principal                                                                 |
|-----------------------------|------------|-------------------------------------------------------------------------------|
| **Verde CFE Principal**     | `#008E60`  | Títulos, encabezados de sección, bordes, botones (estado hover).               |
| **Verde CFE Oscuro**        | `#006B47`  | Botones (estado normal), bordes más gruesos, indicadores seleccionados.       |
| **Verde CFE Muy Oscuro**    | `#004D33`  | Botones (estado presionado), bordes más oscuros, texto en elementos seleccionados. |
| **Verde Claro (Selección)** | `#E8F5E8`  | Fondo de elementos seleccionados (ej. Radio buttons).                         |
| **Blanco Puro**             | `#FFFFFF`  | Fondos principales, texto sobre fondos oscuros.                               |
| **Negro Puro**              | `#000000`  | Texto principal sobre fondos claros (para máximo contraste).                    |
| **Gris Oscuro (Texto)**     | `#495057`  | Texto secundario, subtítulos.                                                 |
| **Gris Claro (Fondo)**      | `#F8F9FA`  | Fondos para secciones o elementos que necesitan un ligero destaque.             |
| **Gris Medio (Bordes)**     | `#CED4DA`  | Bordes sutiles para campos de entrada o elementos no activos.                 |
| **Gris (Indicadores)**      | `#6C757D`  | Bordes de indicadores no seleccionados (ej. Radio buttons).                   |

## 4. Sistema Tipográfico

La aplicación emplea un sistema tipográfico jerárquico basado en la fuente **Noto Sans**, con fallbacks adecuados para asegurar la consistencia visual en diferentes sistemas. La escala tipográfica se basa en un tamaño de **14px** como texto base y un ratio de escala de **1.2 (Escala Mayor Perfecta)**.

### 4.1. Jerarquía y Tamaños de Fuente

| Elemento UI            | Tamaño CSS | Peso Fuente     | Color Típico          | Notas                                       |
|------------------------|------------|-----------------|-----------------------|---------------------------------------------|
| **Título Principal**   | `28px`     | `700` (Bold)    | `#008E60` (Verde CFE) | Identidad de la aplicación.                 |
| **Subtítulo**          | `16px`     | `400` (Normal)  | `#495057` (Gris Oscuro)| Descripción subordinada al título.          |
| **Encabezados Sección**| `16px`     | `600` (Semi-Bold)| `#008E60` (Verde CFE) | Títulos de `QGroupBox` o áreas funcionales. |
| **Botón Principal**    | `15px`     | `600` (Semi-Bold)| `#FFFFFF` (Blanco)    | Para la acción primaria (`Procesar Archivo`).|
| **Texto Base/Etiquetas**| `14px`     | `500` (Medium)  | `#000000` o `#495057`| `QLabel`, botones secundarios.             |
| **Campos de Entrada**  | `13px`     | `400` (Normal)  | `#000000` (Negro)     | Texto dentro de `QLineEdit`.                |
| **Botones Secundarios**| `13px`     | `600` (Semi-Bold)| Depende del estilo    | Acciones de soporte (`Limpiar`, `Cancelar`).|
| **Tooltips**           | `12px`     | `400` (Normal)  | `#000000` (Negro)     | Información contextual.                     |
| **Descripciones**      | `12px`     | `400` (Normal)  | `#495057` (Gris Oscuro)| Texto explicativo subordinado.              |
| **Área de Estado (Log)**| `13px` (`12pt`)| `500` (Medium)  | `#000000` (Negro)     | `QTextEdit` para mensajes de estado.        |
| **Etiqueta Progreso**  | `13pt`     | `Bold`          | `#000000` (Negro)     | Texto sobre la barra de progreso.           |
| **Radio Buttons (Texto)**| `15px` (`16pt`)| `Bold`          | `#006B47` (Verde Oscuro)| Texto de las opciones de modo.        |


### 4.2. Principios Tipográficos Aplicados
*   **Jerarquía Clara:** Diferenciación de 2-4px entre niveles y uso de pesos de fuente específicos.
*   **Legibilidad Optimizada:** `line-height` entre `1.2` y `1.5` según el contexto. Contraste mínimo de `4.5:1` (WCAG AA), buscando el máximo posible donde sea crítico (ej. `21:1` para texto negro sobre blanco).
*   **Consistencia Sistemática:** Uso de una escala matemática y convenciones coherentes.
*   **Adaptación a Contenedores:** El tamaño del texto y el padding están optimizados para el espacio disponible.

## 5. Estilo de Componentes de la Interfaz (Widgets)

Se aplican estilos específicos a los widgets de PyQt6 para lograr la apariencia deseada. A continuación, se describen los estilos clave para los componentes más importantes, basados en la información de los archivos de diseño (los snippets CSS se interpretan para PyQt6).

### 5.1. Ventana Principal
*   **Tamaño Fijo:** `1000px` de ancho por `700px` de alto para asegurar que todo el contenido sea visible sin truncamientos.

### 5.2. Etiquetas (`QLabel`)
*   **Título Principal (`#titleLabel`):**
    *   `font-size: 28px`
    *   `font-weight: 700` (Bold)
    *   `color: #008E60` (Verde CFE Principal)
*   **Subtítulo (`#subtitleLabel`):**
    *   `font-size: 16px`
    *   `font-weight: 400` (Normal)
    *   `color: #495057` (Gris Oscuro)
*   **Etiquetas Generales:**
    *   `font-size: 14px`
    *   `font-weight: 500` (Medium)
*   **Etiquetas de Campos de Entrada:** Mínimo `180px` de ancho.
*   **Etiqueta de Progreso (`#progressLabel`):**
    *   `font-size: 13pt`
    *   `font-weight: bold`
    *   `color: #000000` (Negro Puro)
    *   `background-color: #F8F9FA` (Fondo Gris Claro)
    *   `border: 2px solid #008E60` (Borde Verde CFE Principal)

### 5.3. Campos de Entrada (`QLineEdit`)
*   **General:**
    *   `font-size: 13px`
    *   `font-weight: 400` (Normal)
    *   `padding: 10px 12px`
    *   `min-height: 16px` (altura real determinada por padding y font-size)
    *   `line-height: 1.3`
*   **Campo de Archivo de Entrada (`#input_file_edit`):** Mínimo `600px` de ancho.
*   **Campo de Archivo de Salida (`#output_file_edit`):** Mínimo `720px` de ancho.
*   **Placeholders:** Textos concisos y descriptivos (ej. "Seleccionar archivo Excel...", "Se generará automáticamente").

### 5.4. Botones (`QPushButton`)

*   **Botón Principal de Proceso (`#processButton`):**
    *   `font-size: 15px`
    *   `font-weight: 600` (Semi-Bold)
    *   `color: #FFFFFF` (Texto Blanco)
    *   `padding: 12px 20px`
    *   **Estado Normal:**
        *   `background-color: #006B47` (Verde CFE Oscuro)
        *   `border: 2px solid #004D33` (Verde CFE Muy Oscuro)
    *   **Estado Hover (al pasar el ratón):**
        *   `background-color: #008E60` (Verde CFE Principal)
        *   `border: 2px solid #006B47` (Verde CFE Oscuro)
    *   **Estado Pressed (al presionar):**
        *   `background-color: #004D33` (Verde CFE Muy Oscuro)
        *   `border: 2px solid #003D26` (Un verde aún más oscuro para el borde)
*   **Otros Botones (Secundarios, Limpiar, Cancelar):**
    *   `font-size: 14px` (o `13px` si son más pequeños)
    *   `font-weight: 500` (Medium) o `600` (Semi-Bold)
    *   Estilos visuales coherentes pero menos prominentes que el botón principal.

### 5.5. Contenedores de Sección (`QGroupBox`)
*   `font-size: 16px` (para el título del GroupBox)
*   `font-weight: 600` (Semi-Bold)
*   `color: #008E60` (Verde CFE Principal para el título)
*   Pueden tener bordes y fondos para agrupar visualmente los controles.
*   **Contenedor de Modos (`#modeContainer`):**
    *   `background-color: #FFFFFF` (Blanco)
    *   `border: 3px solid #008E60` (Borde Verde CFE Principal)
    *   `border-radius: 12px` (Esquinas redondeadas)
    *   `padding: 15px`
    *   `margin: 10px 0px`

### 5.6. Radio Buttons (`QRadioButton`) - Estilo Grande (`#modeRadioButtonLarge`)
*   **Texto del Radio Button:**
    *   `font-size: 16pt` (o `15px` según la fuente de `SISTEMA_TIPOGRAFICO_CFE.md`)
    *   `font-weight: bold`
    *   `color: #006B47` (Verde CFE Oscuro) - Estado normal
    *   `padding: 15px`
    *   `min-height: 20px`
    *   `background-color: #F8F9FA` (Fondo Gris Claro) - Estado normal
    *   `border: 3px solid #CED4DA` (Borde Gris Medio) - Estado normal
*   **Estado Seleccionado (`:checked`):**
    *   `background-color: #E8F5E8` (Verde Claro Selección)
    *   `border: 3px solid #006B47` (Borde Verde CFE Oscuro)
    *   `color: #004D33` (Verde CFE Muy Oscuro - para el texto)
*   **Indicador Circular (`::indicator`):**
    *   `width: 26px`
    *   `height: 26px`
    *   `border-radius: 13px` (para hacerlo circular)
    *   `border: 3px solid #6C757D` (Borde Gris Indicador) - Estado normal
    *   `background-color: #FFFFFF` (Blanco) - Estado normal
    *   `margin-right: 15px` (espacio entre el indicador y el texto)
*   **Indicador Seleccionado (`::indicator:checked`):**
    *   `background-color: #006B47` (Relleno Verde CFE Oscuro)
    *   `border: 3px solid #006B47` (Borde Verde CFE Oscuro)

### 5.7. Área de Estado/Log (`QTextEdit` - `#statusTextEdit`)
*   `font-size: 12pt` (o `13px`)
*   `font-weight: 400` (Normal) o `500` (Medium)
*   `color: #000000` (Negro Puro)
*   `background-color: #FFFFFF` (Fondo Blanco Puro)
*   `padding: 15px` (o `12px`)
*   `line-height: 1.4` o `1.5` (para mejorar legibilidad de texto largo)

### 5.8. Barra de Progreso (`QProgressBar`)
*   Debe ser visualmente coherente con la paleta CFE.
*   El texto superpuesto (`#progressLabel`) ya tiene estilos definidos.
*   Los colores de la barra en sí (chunk y fondo) deben usar tonos de la paleta CFE, probablemente verdes.

## 6. Iconografía
*   Los iconos deben ser proporcionales al texto y a los elementos a los que están asociados.
*   Deben seguir el estilo general de la interfaz, siendo claros y funcionales.
*   Si se utilizan iconos de CFE, deben ser los oficiales.

## 7. Uso de Espaciado y Alineación
*   **Padding Generoso:** Se utiliza padding adecuado en botones, campos de entrada y contenedores para evitar una apariencia apretada y mejorar la interacción. (ej. `10-15px`).
*   **Márgenes Consistentes:** Se usan márgenes para separar secciones y elementos, contribuyendo a la organización visual.
*   **Alineación Lógica:** Los elementos se alinean de forma que guíen la vista del usuario y creen un flujo ordenado.

## 8. Conclusión
La esencia visual de la "Herramienta de Limpieza de Excel - CFE" se centra en proyectar la identidad de CFE a través de un diseño profesional, claro y funcional. La aplicación rigurosa de la paleta de colores, el sistema tipográfico y los estilos de componentes garantiza una experiencia de usuario coherente y eficiente, facilitando la adopción y el uso de la herramienta. Este documento sirve como guía para mantener y evolucionar la interfaz de usuario de acuerdo con estos estándares. 