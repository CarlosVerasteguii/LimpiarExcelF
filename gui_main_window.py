"""
Módulo de la interfaz gráfica principal - DISEÑO MODERNO.
Implementa una interfaz tipo wizard con cards y diseño visual limpio.
"""

import sys
import threading
from queue import Queue, Empty
from pathlib import Path
from typing import Optional

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget,
    QPushButton, QLabel, QLineEdit, QTextEdit, QFileDialog, 
    QProgressBar, QGroupBox, QMessageBox, QFrame, QRadioButton, 
    QButtonGroup, QScrollArea, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import QTimer, pyqtSignal, QObject, Qt
from PyQt6.QtGui import QFont, QPalette, QColor, QFontDatabase

from constants import TITULO_APLICACION, VENTANA_ANCHO, VENTANA_ALTO, MODO_LIMPIAR_COMPLETO, MODO_LIMPIAR_Y_PULIR, MODO_LIMPIAR_Y_PULIR_SECUENCIAL
from excel_processor import ExcelProcessor


class ProcessingSignals(QObject):
    """Señales para comunicación con hilos de procesamiento."""
    progress_updated = pyqtSignal(str)
    processing_finished = pyqtSignal(bool, str)


class ExcelCleanerMainWindow(QMainWindow):
    """
    Ventana principal con diseño moderno tipo wizard.
    Interfaz limpia y visual con cards organizadas por pasos.
    """
    
    def __init__(self):
        super().__init__()
        self.excel_processor = ExcelProcessor()
        self.processing_thread: Optional[threading.Thread] = None
        self.result_queue = Queue()
        self.signals = ProcessingSignals()
        self.check_timer = QTimer()
        
        # Variables para almacenar rutas de archivos
        self.current_input_path: Optional[str] = None
        self.current_output_path: Optional[str] = None
        
        # Variables para el proceso secuencial
        self.is_sequential_process: bool = False
        self.clean_file_path: Optional[str] = None
        self.clean_and_polish_input_path: Optional[str] = None
        
        # Variables para los nuevos flujos
        self.is_clean_with_polish_mode: bool = False
        self.is_automatic_clean_and_polish: bool = False
        self.clean_with_polish_input_path: Optional[str] = None
        
        self._setup_fonts()
        self._setup_ui()
        self._connect_signals()
        self._apply_modern_styles()
    
    def _setup_fonts(self) -> None:
        """Configura las fuentes de la aplicación."""
        available_fonts = QFontDatabase.families()
        
        if "Segoe UI" in available_fonts:
            self.main_font_family = "Segoe UI"
        elif "Ubuntu" in available_fonts:
            self.main_font_family = "Ubuntu"
        else:
            self.main_font_family = "Arial"
        
        self.mono_font_family = "Consolas" if "Consolas" in available_fonts else "Courier New"
    
    def _setup_ui(self) -> None:
        """Configura la interfaz moderna tipo wizard."""
        self.setWindowTitle(TITULO_APLICACION)
        self.setFixedSize(800, 650)
        
        # Widget central con scroll
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Header
        self._create_header(main_layout)
        
        # Contenido principal con scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setSpacing(20)
        scroll_layout.setContentsMargins(30, 30, 30, 30)
        
        # Cards del wizard
        self._create_step_cards(scroll_layout)
        
        # Espaciador al final
        scroll_layout.addStretch()
        
        scroll_area.setWidget(scroll_widget)
        main_layout.addWidget(scroll_area)
        
        # Footer con botones principales
        self._create_footer(main_layout)
    
    def _create_header(self, layout: QVBoxLayout) -> None:
        """Crea el header moderno."""
        header = QWidget()
        header.setObjectName("header")
        header.setFixedHeight(80)
        
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(30, 20, 30, 20)
        
        # Icono/Logo (simulado con emoji)
        logo_label = QLabel("📊")
        logo_label.setObjectName("logo")
        
        # Título y subtítulo
        title_container = QWidget()
        title_layout = QVBoxLayout(title_container)
        title_layout.setSpacing(2)
        title_layout.setContentsMargins(15, 0, 0, 0)
        
        title_label = QLabel("Limpieza de Excel CFE")
        title_label.setObjectName("headerTitle")
        
        subtitle_label = QLabel("Procesador de archivos Excel para CFE")
        subtitle_label.setObjectName("headerSubtitle")
        
        title_layout.addWidget(title_label)
        title_layout.addWidget(subtitle_label)
        
        header_layout.addWidget(logo_label)
        header_layout.addWidget(title_container)
        header_layout.addStretch()
        
        layout.addWidget(header)
    
    def _create_step_cards(self, layout: QVBoxLayout) -> None:
        """Crea las cards del wizard por pasos."""
        
        # PASO 1: Selección de archivo
        self._create_file_card(layout)
        
        # PASO 2: Modo de procesamiento
        self._create_mode_card(layout)
        
        # PASO 3: Estado y progreso
        self._create_status_card(layout)
    
    def _create_file_card(self, layout: QVBoxLayout) -> None:
        """Card para selección de archivos."""
        card = QWidget()
        card.setObjectName("card")
        
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(20)
        card_layout.setContentsMargins(25, 25, 25, 25)
        
        # Header de la card
        step_header = QWidget()
        step_layout = QHBoxLayout(step_header)
        step_layout.setContentsMargins(0, 0, 0, 0)
        
        step_number = QLabel("1")
        step_number.setObjectName("stepNumber")
        
        step_title = QLabel("Seleccionar Archivo")
        step_title.setObjectName("stepTitle")
        
        step_layout.addWidget(step_number)
        step_layout.addWidget(step_title)
        step_layout.addStretch()
        
        # Contenido de archivo
        file_content = QWidget()
        file_content_layout = QVBoxLayout(file_content)
        file_content_layout.setSpacing(15)
        
        # Área de selección de archivo
        file_selector = QWidget()
        file_selector.setObjectName("fileSelector")
        file_selector_layout = QVBoxLayout(file_selector)
        file_selector_layout.setSpacing(10)
        file_selector_layout.setContentsMargins(20, 20, 20, 20)
        
        # Icono y texto
        file_icon = QLabel("📁")
        file_icon.setObjectName("fileIcon")
        file_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        file_text = QLabel("Haz clic para seleccionar tu archivo Excel")
        file_text.setObjectName("fileText")
        file_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.file_path_label = QLabel("Ningún archivo seleccionado")
        self.file_path_label.setObjectName("filePath")
        self.file_path_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.browse_btn = QPushButton("Examinar Archivo")
        self.browse_btn.setObjectName("primaryButton")
        
        file_selector_layout.addWidget(file_icon)
        file_selector_layout.addWidget(file_text)
        file_selector_layout.addWidget(self.file_path_label)
        file_selector_layout.addWidget(self.browse_btn)
        
        # Output automático
        output_info = QWidget()
        output_info.setObjectName("outputInfo")
        output_info_layout = QVBoxLayout(output_info)
        output_info_layout.setSpacing(8)
        output_info_layout.setContentsMargins(15, 15, 15, 15)
        
        output_title = QLabel("📥 Archivo de salida")
        output_title.setObjectName("outputTitle")
        
        self.output_path_label = QLabel("Se generará automáticamente al seleccionar archivo")
        self.output_path_label.setObjectName("outputPath")
        
        output_info_layout.addWidget(output_title)
        output_info_layout.addWidget(self.output_path_label)
        
        file_content_layout.addWidget(file_selector)
        file_content_layout.addWidget(output_info)
        
        card_layout.addWidget(step_header)
        card_layout.addWidget(file_content)
        
        layout.addWidget(card)
    
    def _create_mode_card(self, layout: QVBoxLayout) -> None:
        """Card para selección de modo."""
        card = QWidget()
        card.setObjectName("card")
        
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(20)
        card_layout.setContentsMargins(25, 25, 25, 25)
        
        # Header de la card
        step_header = QWidget()
        step_layout = QHBoxLayout(step_header)
        step_layout.setContentsMargins(0, 0, 0, 0)
        
        step_number = QLabel("2")
        step_number.setObjectName("stepNumber")
        
        step_title = QLabel("Seleccionar Modo")
        step_title.setObjectName("stepTitle")
        
        step_layout.addWidget(step_number)
        step_layout.addWidget(step_title)
        step_layout.addStretch()
        
        # Opciones de modo
        modes_container = QWidget()
        modes_layout = QHBoxLayout(modes_container)
        modes_layout.setSpacing(20)
        
        # Modo Limpiar (con pregunta de pulido al final)
        mode_clean = QWidget()
        mode_clean.setObjectName("modeOption")
        mode_clean_layout = QVBoxLayout(mode_clean)
        mode_clean_layout.setSpacing(15)
        mode_clean_layout.setContentsMargins(20, 20, 20, 20)
        
        self.mode_completo_radio = QRadioButton()
        self.mode_completo_radio.setChecked(True)
        self.mode_completo_radio.setObjectName("modeRadio")
        
        clean_icon = QLabel("🔧")
        clean_icon.setObjectName("modeIcon")
        clean_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        clean_title = QLabel("LIMPIAR")
        clean_title.setObjectName("modeTitle")
        clean_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        clean_desc = QLabel("Procesa y estructura el archivo Excel. Al finalizar preguntará si deseas pulirlo.")
        clean_desc.setObjectName("modeDesc")
        clean_desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        clean_desc.setWordWrap(True)
        
        mode_clean_layout.addWidget(self.mode_completo_radio, 0, Qt.AlignmentFlag.AlignCenter)
        mode_clean_layout.addWidget(clean_icon)
        mode_clean_layout.addWidget(clean_title)
        mode_clean_layout.addWidget(clean_desc)
        
        # Modo Limpiar y Pulir Automático
        mode_clean_polish = QWidget()
        mode_clean_polish.setObjectName("modeOption")
        mode_clean_polish_layout = QVBoxLayout(mode_clean_polish)
        mode_clean_polish_layout.setSpacing(15)
        mode_clean_polish_layout.setContentsMargins(20, 20, 20, 20)
        
        self.mode_limpiar_y_pulir_radio = QRadioButton()
        self.mode_limpiar_y_pulir_radio.setObjectName("modeRadio")
        
        clean_polish_icon = QLabel("🔧⚡")
        clean_polish_icon.setObjectName("modeIcon")
        clean_polish_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        clean_polish_title = QLabel("LIMPIAR Y PULIR")
        clean_polish_title.setObjectName("modeTitle")
        clean_polish_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        clean_polish_desc = QLabel("Proceso automático completo: limpia el archivo y luego lo filtra para obtener equipos de cómputo organizados por R.P.E. con subtotales")
        clean_polish_desc.setObjectName("modeDesc")
        clean_polish_desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        clean_polish_desc.setWordWrap(True)
        
        mode_clean_polish_layout.addWidget(self.mode_limpiar_y_pulir_radio, 0, Qt.AlignmentFlag.AlignCenter)
        mode_clean_polish_layout.addWidget(clean_polish_icon)
        mode_clean_polish_layout.addWidget(clean_polish_title)
        mode_clean_polish_layout.addWidget(clean_polish_desc)
        
        # Grupo de radio buttons (solo 2 opciones ahora)
        self.processing_mode_group = QButtonGroup()
        self.processing_mode_group.addButton(self.mode_completo_radio, 0)
        self.processing_mode_group.addButton(self.mode_limpiar_y_pulir_radio, 1)
        
        modes_layout.addWidget(mode_clean)
        modes_layout.addWidget(mode_clean_polish)
        
        card_layout.addWidget(step_header)
        card_layout.addWidget(modes_container)
        
        layout.addWidget(card)
    
    def _create_status_card(self, layout: QVBoxLayout) -> None:
        """Card para estado y progreso."""
        card = QWidget()
        card.setObjectName("card")
        
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(20)
        card_layout.setContentsMargins(25, 25, 25, 25)
        
        # Header de la card
        step_header = QWidget()
        step_layout = QHBoxLayout(step_header)
        step_layout.setContentsMargins(0, 0, 0, 0)
        
        step_number = QLabel("3")
        step_number.setObjectName("stepNumber")
        
        step_title = QLabel("Estado del Proceso")
        step_title.setObjectName("stepTitle")
        
        step_layout.addWidget(step_number)
        step_layout.addWidget(step_title)
        step_layout.addStretch()
        
        # Estado actual
        self.status_indicator = QLabel("⚪")
        self.status_indicator.setObjectName("statusIndicator")
        self.status_indicator.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.status_message = QLabel("Listo para procesar")
        self.status_message.setObjectName("statusMessage")
        self.status_message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Barra de progreso
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("progressBar")
        self.progress_bar.setVisible(False)
        
        # Log de actividad
        log_title = QLabel("📋 Actividad")
        log_title.setObjectName("logTitle")
        
        self.status_text = QTextEdit()
        self.status_text.setObjectName("statusLog")
        self.status_text.setMaximumHeight(120)
        self.status_text.setReadOnly(True)
        self.status_text.append("✅ Sistema listo")
        self.status_text.append("📁 Selecciona un archivo Excel para comenzar")
        
        card_layout.addWidget(step_header)
        card_layout.addWidget(self.status_indicator)
        card_layout.addWidget(self.status_message)
        card_layout.addWidget(self.progress_bar)
        card_layout.addWidget(log_title)
        card_layout.addWidget(self.status_text)
        
        layout.addWidget(card)
    
    def _create_footer(self, layout: QVBoxLayout) -> None:
        """Crea el footer con botones principales."""
        footer = QWidget()
        footer.setObjectName("footer")
        footer.setFixedHeight(80)
        
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(30, 20, 30, 20)
        footer_layout.setSpacing(15)
        
        # Botones secundarios
        self.clear_btn = QPushButton("Limpiar")
        self.clear_btn.setObjectName("secondaryButton")
        
        self.cancel_btn = QPushButton("Cancelar")
        self.cancel_btn.setObjectName("cancelButton")
        self.cancel_btn.setEnabled(False)
        
        # Espaciador
        footer_layout.addStretch()
        
        # Botón principal
        self.process_btn = QPushButton("🚀 Procesar Archivo")
        self.process_btn.setObjectName("processButton")
        self.process_btn.setEnabled(False)
        
        footer_layout.addWidget(self.clear_btn)
        footer_layout.addWidget(self.cancel_btn)
        footer_layout.addWidget(self.process_btn)
        
        layout.addWidget(footer)
    
    def _connect_signals(self) -> None:
        """Conecta las señales y slots."""
        self.browse_btn.clicked.connect(self._browse_input_file)
        self.process_btn.clicked.connect(self._start_processing)
        self.cancel_btn.clicked.connect(self._cancel_processing)
        self.clear_btn.clicked.connect(self._clear_form)
        
        self.signals.progress_updated.connect(self._update_progress)
        self.signals.processing_finished.connect(self._processing_finished)
        
        self.check_timer.timeout.connect(self._check_processing_result)
    
    def _apply_modern_styles(self) -> None:
        """Aplica los estilos modernos con diseño de cards."""
        self.setStyleSheet(f"""
            /* ================================
               DISEÑO MODERNO TIPO CARDS - CFE
               ================================ */
            
            QMainWindow {{
                background: #F8F9FA;
                font-family: "{self.main_font_family}";
                font-size: 14px;
                color: #2C3E50;
            }}
            
            /* HEADER */
            #header {{
                background: #008E60;
                border-bottom: 3px solid #004D33;
            }}
            
            #logo {{
                font-size: 32px;
                color: #FFFFFF;
                padding: 10px;
                background: rgba(255, 255, 255, 0.1);
                border-radius: 8px;
            }}
            
            #headerTitle {{
                font-size: 24px;
                font-weight: 700;
                color: #FFFFFF;
                margin: 0px;
            }}
            
            #headerSubtitle {{
                font-size: 14px;
                font-weight: 400;
                color: #E8F5E8;
                margin: 0px;
            }}
            
            /* CARDS */
            #card {{
                background-color: #FFFFFF;
                border: 2px solid #E9ECEF;
                border-radius: 16px;
                margin: 10px 0px;
                padding: 5px;
            }}
            
            #card:hover {{
                border: 2px solid #008E60;
            }}
            
            /* STEP NUMBERS */
            #stepNumber {{
                background: #008E60;
                color: #FFFFFF;
                font-size: 16px;
                font-weight: 700;
                border-radius: 20px;
                min-width: 40px;
                max-width: 40px;
                min-height: 40px;
                max-height: 40px;
                text-align: center;
                line-height: 40px;
                margin-right: 15px;
            }}
            
            #stepTitle {{
                font-size: 20px;
                font-weight: 600;
                color: #2C3E50;
                margin: 8px 0px;
            }}
            
            /* FILE SELECTOR */
            #fileSelector {{
                background: #F0F8F0;
                border: 2px dashed #008E60;
                border-radius: 12px;
                min-height: 180px;
            }}
            
            #fileSelector:hover {{
                background: #E0F2E0;
                border: 2px dashed #006B47;
            }}
            
            #fileIcon {{
                font-size: 48px;
                color: #008E60;
                margin: 10px;
            }}
            
            #fileText {{
                font-size: 16px;
                font-weight: 500;
                color: #2C3E50;
                margin: 5px;
            }}
            
            #filePath {{
                font-size: 13px;
                font-weight: 400;
                color: #495057;
                margin: 8px;
                padding: 8px 12px;
                background-color: rgba(255, 255, 255, 0.85);
                border-radius: 6px;
            }}
            
            /* OUTPUT INFO */
            #outputInfo {{
                background-color: #F8F9FA;
                border: 1px solid #E9ECEF;
                border-radius: 8px;
            }}
            
            #outputTitle {{
                font-size: 14px;
                font-weight: 600;
                color: #495057;
                margin: 0px;
            }}
            
            #outputPath {{
                font-size: 12px;
                font-weight: 400;
                color: #495057;
                margin: 0px;
            }}
            
            /* MODE OPTIONS */
            #modeOption {{
                background-color: #FFFFFF;
                border: 2px solid #E9ECEF;
                border-radius: 12px;
                min-height: 200px;
                padding: 5px;
            }}
            
            #modeOption:hover {{
                background-color: #F0F8F0;
                border: 2px solid #008E60;
            }}
            
            #modeRadio {{
                font-size: 16px;
                margin: 5px;
            }}
            
            #modeRadio::indicator {{
                width: 20px;
                height: 20px;
                border-radius: 10px;
                border: 2px solid #6C757D;
                background-color: #FFFFFF;
            }}
            
            #modeRadio::indicator:checked {{
                background-color: #008E60;
                border: 2px solid #006B47;
            }}
            
            #modeRadio::indicator:hover {{
                border: 2px solid #008E60;
            }}
            
            #modeIcon {{
                font-size: 40px;
                color: #008E60;
                margin: 10px;
            }}
            
            #modeTitle {{
                font-size: 18px;
                font-weight: 700;
                color: #2C3E50;
                margin: 8px;
            }}
            
            #modeDesc {{
                font-size: 13px;
                font-weight: 400;
                color: #495057;
                margin: 8px;
                line-height: 1.4;
            }}
            
            /* STATUS ELEMENTS */
            #statusIndicator {{
                font-size: 64px;
                margin: 15px;
            }}
            
            #statusMessage {{
                font-size: 18px;
                font-weight: 600;
                color: #2C3E50;
                margin: 10px;
            }}
            
            #progressBar {{
                border: 2px solid #008E60;
                border-radius: 8px;
                background-color: #F8F9FA;
                text-align: center;
                color: #2C3E50;
                font-weight: 500;
                font-size: 12px;
                min-height: 30px;
                margin: 10px 0px;
            }}
            
            #progressBar::chunk {{
                background: #008E60;
                border-radius: 6px;
            }}
            
            #logTitle {{
                font-size: 14px;
                font-weight: 600;
                color: #495057;
                margin: 10px 0px 5px 0px;
            }}
            
            #statusLog {{
                font-family: "{self.mono_font_family}";
                font-size: 12px;
                line-height: 1.4;
                padding: 12px;
                border: 1px solid #DEE2E6;
                border-radius: 8px;
                background-color: #FFFFFF;
                color: #495057;
                selection-background-color: #008E60;
                selection-color: #FFFFFF;
            }}
            
            /* FOOTER */
            #footer {{
                background-color: #FFFFFF;
                border-top: 1px solid #DEE2E6;
            }}
            
            /* BUTTONS */
            #primaryButton {{
                background: #008E60;
                color: #FFFFFF;
                font-size: 14px;
                font-weight: 600;
                padding: 12px 24px;
                border: none;
                border-radius: 8px;
                min-height: 20px;
            }}
            
            #primaryButton:hover {{
                background: #00A575;
            }}
            
            #primaryButton:pressed {{
                background: #006B47;
            }}
            
            #processButton {{
                background: #008E60;
                color: #FFFFFF;
                font-size: 16px;
                font-weight: 700;
                padding: 15px 30px;
                border: none;
                border-radius: 10px;
                min-height: 25px;
            }}
            
            #processButton:hover {{
                background: #00A575;
            }}
            
            #processButton:disabled {{
                background-color: #B3D9CC;
                color: #F8F9FA;
            }}
            
            #secondaryButton {{
                background-color: #6C757D;
                color: #FFFFFF;
                font-size: 13px;
                font-weight: 600;
                padding: 10px 18px;
                border: none;
                border-radius: 6px;
            }}
            
            #secondaryButton:hover {{
                background-color: #5A6268;
            }}
            
            #cancelButton {{
                background-color: #E74C3C;
                color: #FFFFFF;
                font-size: 13px;
                font-weight: 600;
                padding: 10px 18px;
                border: none;
                border-radius: 6px;
            }}
            
            #cancelButton:hover {{
                background-color: #C0392B;
            }}
            
            #cancelButton:disabled {{
                background-color: #F5CAC6;
                color: #FFFFFF;
            }}
            
            /* SCROLL AREA */
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            
            QScrollBar:vertical {{
                background-color: #F8F9FA;
                width: 12px;
                border-radius: 6px;
            }}
            
            QScrollBar::handle:vertical {{
                background-color: #CED4DA;
                border-radius: 6px;
                min-height: 20px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background-color: #ADB5BD;
            }}
        """)
    
    def _browse_input_file(self) -> None:
        """Abre el diálogo para seleccionar archivo de entrada."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar archivo Excel - CFE",
            "",
            "Archivos Excel (*.xls *.xlsx);;Todos los archivos (*)"
        )
        
        if file_path:
            # Guardar la ruta completa para usar después
            self.current_input_path = file_path
            
            # Actualizar UI con solo el nombre del archivo
            self.file_path_label.setText(f"📁 {Path(file_path).name}")
            self._generate_output_path(file_path)
            
            # Actualizar estado
            self.status_indicator.setText("🟡")
            self.status_message.setText("Archivo seleccionado - Listo para procesar")
            
            # Habilitar botón de procesar
            self.process_btn.setEnabled(True)
            
            # Log mejorado
            input_name = Path(file_path).name
            file_size = Path(file_path).stat().st_size
            
            self.status_text.append(f"\n🎯 ARCHIVO CARGADO:")
            self.status_text.append(f"   📄 {input_name}")
            self.status_text.append(f"   📊 {file_size/1024:.1f} KB")
            self.status_text.append(f"   📂 {Path(file_path).parent}")
            self.status_text.append(f"   ✅ Listo para procesar")
            
            # Auto-scroll
            cursor = self.status_text.textCursor()
            cursor.movePosition(cursor.MoveOperation.End)
            self.status_text.setTextCursor(cursor)
    
    def _generate_output_path(self, input_path: str) -> None:
        """Genera automáticamente la ruta de salida."""
        output_path = self.excel_processor._generate_output_path(input_path)
        self.output_path_label.setText(f"📥 {Path(output_path).name}")
        # Guardar la ruta completa para usar después
        self.current_output_path = output_path
    
    def _start_processing(self) -> None:
        """Inicia el procesamiento del archivo."""
        # Verificar que tenemos la ruta del archivo
        if not hasattr(self, 'current_input_path') or not self.current_input_path:
            QMessageBox.warning(self, "Error", "Por favor selecciona un archivo antes de procesar")
            return
        
        # Verificar que el archivo existe
        input_path = self.current_input_path
        if not Path(input_path).exists():
            QMessageBox.warning(self, "Error", f"El archivo seleccionado ya no existe:\n{input_path}")
            return
        
        output_path = self.current_output_path
        
        # Obtener modo
        if self.mode_completo_radio.isChecked():
            # Modo LIMPIAR: hacer limpieza y luego preguntar si quiere pulir
            self._start_clean_with_polish_option(input_path, output_path)
            return
        elif self.mode_limpiar_y_pulir_radio.isChecked():
            # Modo LIMPIAR Y PULIR: hacer ambos automáticamente
            self._start_clean_and_polish_automatic(input_path)
            return
    
    def _cancel_processing(self) -> None:
        """Cancela el procesamiento actual."""
        self.excel_processor.stop_processing()
        self.cancel_btn.setEnabled(False)
        
        # Restaurar estado
        self.status_indicator.setText("🔴")
        self.status_message.setText("Procesamiento cancelado")
        self.progress_bar.setVisible(False)
        
        # Rehabilitar controles
        self._restore_ui_after_processing()
        
        self.status_text.append("❌ Procesamiento cancelado por el usuario")
    
    def _clear_form(self) -> None:
        """Limpia el formulario."""
        # Limpiar campos
        self.file_path_label.setText("Ningún archivo seleccionado")
        self.output_path_label.setText("Se generará automáticamente al seleccionar archivo")
        
        # Limpiar rutas almacenadas
        self.current_input_path = None
        self.current_output_path = None
        
        # Restaurar estado visual
        self.status_indicator.setText("⚪")
        self.status_message.setText("Listo para procesar")
        self.progress_bar.setVisible(False)
        
        # Limpiar log
        self.status_text.clear()
        self.status_text.append("✅ Sistema listo")
        self.status_text.append("📁 Selecciona un archivo Excel para comenzar")
        
        # Restaurar botones
        self.browse_btn.setEnabled(True)
        self.clear_btn.setEnabled(True)
        self.process_btn.setEnabled(False)
        self.cancel_btn.setEnabled(False)
        self.mode_completo_radio.setEnabled(True)
        self.mode_limpiar_y_pulir_radio.setEnabled(True)
        
        # Resetear modo
        self.mode_completo_radio.setChecked(True)
        
        # Limpiar variables de estado
        self.is_clean_with_polish_mode = False
        self.is_automatic_clean_and_polish = False
        self.clean_with_polish_input_path = None
        self.clean_and_polish_input_path = None
    
    def _progress_callback(self, message: str) -> None:
        """Callback para reportar progreso."""
        self.signals.progress_updated.emit(message)
    
    def _update_progress(self, message: str) -> None:
        """Actualiza el progreso en la UI."""
        self.status_message.setText(message)
        self.status_text.append(f"   {message}")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
    
    def _check_processing_result(self) -> None:
        """Verifica el resultado del procesamiento."""
        try:
            result_type, result_data = self.result_queue.get_nowait()
            self.check_timer.stop()
            
            if result_type == "success":
                # Procesamiento normal completado - verificar si es modo con pregunta de pulido
                if hasattr(self, 'is_clean_with_polish_mode') and self.is_clean_with_polish_mode:
                    self._handle_clean_with_polish_question(result_data)
                else:
                    self.signals.processing_finished.emit(True, result_data)
            elif result_type == "clean_completed_auto":
                # Limpieza completada en modo automático, continuar con pulido
                self._handle_clean_completed_auto(result_data)
            elif result_type == "polish_completed":
                # Pulido completado, mostrar estadísticas
                self._handle_polish_completed(result_data)
            else:
                # Error en procesamiento
                self.signals.processing_finished.emit(False, result_data)
            
        except Empty:
            pass
    
    def _handle_clean_with_polish_question(self, clean_file_path: str) -> None:
        """Maneja la finalización de la limpieza en modo normal y pregunta sobre el pulido."""
        # Restaurar controles parcialmente
        self.progress_bar.setVisible(False)
        self.status_indicator.setText("✅")
        self.status_message.setText("Limpieza completada")
        
        self.status_text.append(f"\n✅ LIMPIEZA COMPLETADA:")
        self.status_text.append(f"   📁 Archivo limpio guardado en:")
        self.status_text.append(f"   {clean_file_path}")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
        
        # Almacenar la ruta para posible pulido
        self.clean_file_path = clean_file_path
        
        # Preguntar al usuario si quiere pulir
        self._ask_user_for_polish(clean_file_path)
    
    def _handle_clean_completed_auto(self, clean_file_path: str) -> None:
        """Maneja la finalización de la limpieza en modo automático y continúa con el pulido."""
        # No restaurar controles, continuar con pulido automáticamente
        self.status_text.append(f"\n✅ LIMPIEZA COMPLETADA:")
        self.status_text.append(f"   📁 Archivo limpio guardado en:")
        self.status_text.append(f"   {clean_file_path}")
        self.status_text.append(f"\n⚡ INICIANDO PULIDO AUTOMÁTICO:")
        self.status_text.append(f"   📝 Paso 2: Filtrado de equipos de cómputo...")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
        
        # Iniciar pulido automáticamente
        self.processing_thread = threading.Thread(
            target=self._polish_worker,
            args=(clean_file_path,)
        )
        self.processing_thread.start()
        self.check_timer.start(100)
    
    def _ask_user_for_polish(self, clean_file_path: str) -> None:
        """Pregunta al usuario si desea pulir el archivo recién limpiado."""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Pulir Archivo - CFE")
        msg_box.setIcon(QMessageBox.Icon.Question)
        
        # Texto con estilo mejorado para mejor legibilidad
        msg_box.setText(f"""
            <div style='font-size: 14pt; text-align: center; color: #2C3E50;'>
                <h2 style='color: #008E60; margin: 20px; font-weight: bold;'>🔧✨ Limpieza Completada</h2>
                <p style='margin: 15px; color: #2C3E50;'>El archivo ha sido limpiado exitosamente.</p>
                <div style='background: #FFFFFF; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #E9ECEF;'>
                    <strong style='color: #2C3E50; font-size: 14pt;'>¿Deseas también pulir el archivo?</strong><br><br>
                    <span style='color: #2C3E50;'>El pulido filtrará el archivo para conservar únicamente<br>
                    equipos de cómputo organizados por R.P.E. con subtotales.</span><br><br>
                    <small style='color: #495057;'>Se generará un reporte estructurado con:<br>
                    • Encabezados por R.P.E.<br>
                    • Equipos agrupados por persona<br>
                    • Subtotales automáticos</small>
                </div>
                <p style='font-size: 12pt; color: #495057;'>El archivo original limpio se conservará intacto.</p>
            </div>
        """)
        
        # Botones personalizados
        yes_btn = msg_box.addButton("✨ Sí, Pulir", QMessageBox.ButtonRole.YesRole)
        no_btn = msg_box.addButton("❌ No, Solo Limpiar", QMessageBox.ButtonRole.NoRole)
        msg_box.setDefaultButton(no_btn)
        
        # Mostrar diálogo
        msg_box.exec()
        
        # Procesar respuesta
        if msg_box.clickedButton() == yes_btn:
            self._start_polish_process(clean_file_path)
        else:
            self._finish_clean_only_process(clean_file_path)
    
    def _start_polish_process(self, clean_file_path: str) -> None:
        """Inicia el proceso de pulido."""
        self.status_indicator.setText("🔄")
        self.status_message.setText("Iniciando proceso de pulido...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        
        self.status_text.append(f"\n⚡ INICIANDO PULIDO:")
        self.status_text.append(f"   📝 Paso 2: Filtrado de equipos de cómputo...")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
        
        # Iniciar proceso de pulido
        self.processing_thread = threading.Thread(
            target=self._polish_worker,
            args=(clean_file_path,)
        )
        self.processing_thread.start()
        self.check_timer.start(100)
    
    def _polish_worker(self, clean_file_path: str) -> None:
        """Worker para el proceso de pulido."""
        try:
            pulido_path, stats = self.excel_processor.polish_clean_file(
                clean_file_path=clean_file_path,
                progress_callback=self._progress_callback,
                error_callback=lambda msg: self.result_queue.put(("error", msg))
            )
            
            if not pulido_path:
                self.result_queue.put(("error", "Error en el proceso de pulido"))
                return
            
            # Comunicar éxito del pulido con estadísticas
            self.result_queue.put(("polish_completed", (pulido_path, stats)))
            
        except Exception as e:
            self.result_queue.put(("error", f"Error en el proceso de pulido: {str(e)}"))
    
    def _finish_clean_only_process(self, clean_file_path: str) -> None:
        """Finaliza el proceso cuando el usuario solo quiere limpiar."""
        # Restaurar UI completamente
        self._restore_ui_after_processing()
        
        self.status_indicator.setText("🟢")
        self.status_message.setText("Proceso completado - Solo limpieza")
        
        self.status_text.append(f"\n🎉 PROCESO COMPLETADO:")
        self.status_text.append(f"   ✅ Solo limpieza realizada")
        self.status_text.append(f"   📁 Archivo disponible en: {clean_file_path}")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
        
        # Modal informativo con mejor contraste
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("✅ Proceso Completado - CFE")
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.setText(f"""
            <div style='font-size: 14pt; text-align: center; color: #2C3E50;'>
                <h2 style='color: #008E60; margin: 20px; font-weight: bold;'>🎉 ¡Limpieza Completada!</h2>
                <p style='margin: 15px; color: #2C3E50;'>El archivo ha sido limpiado exitosamente.</p>
                <div style='background: #FFFFFF; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #E9ECEF;'>
                    <strong style='color: #2C3E50;'>📁 Ubicación:</strong><br>
                    <code style='font-size: 11pt; background: #F8F9FA; padding: 3px 6px; border-radius: 3px; border: 1px solid #DDD; color: #2C3E50;'>{clean_file_path}</code>
                </div>
            </div>
        """)
        msg_box.exec()
    
    def _restore_ui_after_processing(self) -> None:
        """Restaura la UI después del procesamiento."""
        self.process_btn.setEnabled(True)
        self.cancel_btn.setEnabled(False)
        self.browse_btn.setEnabled(True)
        self.clear_btn.setEnabled(True)
        self.mode_completo_radio.setEnabled(True)
        self.mode_limpiar_y_pulir_radio.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        # Limpiar variables del proceso secuencial
        if hasattr(self, 'is_sequential_process'):
            self.is_sequential_process = False
        if hasattr(self, 'clean_file_path'):
            self.clean_file_path = None
        if hasattr(self, 'is_clean_with_polish_mode'):
            self.is_clean_with_polish_mode = False
        if hasattr(self, 'is_automatic_clean_and_polish'):
            self.is_automatic_clean_and_polish = False
        if hasattr(self, 'clean_with_polish_input_path'):
            self.clean_with_polish_input_path = None
        if hasattr(self, 'clean_and_polish_input_path'):
            self.clean_and_polish_input_path = None
    
    def _handle_polish_completed(self, result_data: tuple) -> None:
        """Maneja la finalización del proceso de pulido."""
        pulido_path, stats = result_data
        
        # Restaurar UI completamente
        self._restore_ui_after_processing()
        
        self.status_indicator.setText("🟢")
        self.status_message.setText("¡Proceso completo: Limpieza y Pulido!")
        
        self.status_text.append(f"\n🎉 PROCESO COMPLETO - LIMPIAR Y PULIR:")
        self.status_text.append(f"   ✅ Limpieza: Completada")
        self.status_text.append(f"   ✅ Pulido: Completado")
        self.status_text.append(f"   📊 Estadísticas del pulido:")
        self.status_text.append(f"       • Filas antes: {stats.get('filas_antes', 0)}")
        self.status_text.append(f"       • Filas después: {stats.get('filas_despues', 0)}")
        self.status_text.append(f"       • Filas eliminadas: {stats.get('eliminadas', 0)}")
        self.status_text.append(f"       • Equipos de cómputo: {stats.get('equipos_computo', 0)}")
        self.status_text.append(f"       • Info personas: {stats.get('info_personas', 0)}")
        self.status_text.append(f"   📁 Archivos generados:")
        self.status_text.append(f"       • Limpio: {stats.get('archivo_origen', 'N/A')}")
        self.status_text.append(f"       • Pulido: {pulido_path}")
        
        # Auto-scroll
        cursor = self.status_text.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.status_text.setTextCursor(cursor)
        
        # Modal de éxito con estadísticas detalladas
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("✅ Proceso Completado - CFE")
        msg_box.setIcon(QMessageBox.Icon.Information)
        
        # Calcular porcentaje de reducción
        filas_antes = stats.get('filas_antes', 0)
        filas_despues = stats.get('filas_despues', 0)
        porcentaje_reduccion = ((filas_antes - filas_despues) / filas_antes * 100) if filas_antes > 0 else 0
        
        # Estilos mejorados para el cuadro de diálogo con mejor contraste y legibilidad
        msg_box.setText(f"""
            <div style='font-size: 14pt; text-align: center; color: #2C3E50;'>
                <h2 style='color: #008E60; margin: 20px; font-weight: bold;'>🎉 ¡Proceso Completo!</h2>
                <p style='margin: 15px; color: #2C3E50;'>Limpieza y pulido completados exitosamente.</p>
                
                <div style='background: #FFFFFF; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #E9ECEF;'>
                    <h3 style='color: #008E60; margin: 10px 0; font-weight: bold;'>📊 Estadísticas del Pulido</h3>
                    <table style='margin: 10px auto; text-align: left; color: #2C3E50;'>
                        <tr><td style='padding: 5px 10px;'><strong>Filas originales:</strong></td><td style='padding: 5px 10px;'>{filas_antes}</td></tr>
                        <tr><td style='padding: 5px 10px;'><strong>Filas conservadas:</strong></td><td style='padding: 5px 10px;'>{filas_despues}</td></tr>
                        <tr><td style='padding: 5px 10px;'><strong>Filas eliminadas:</strong></td><td style='padding: 5px 10px;'>{stats.get('eliminadas', 0)}</td></tr>
                        <tr><td style='padding: 5px 10px;'><strong>Reducción:</strong></td><td style='padding: 5px 10px;'>{porcentaje_reduccion:.1f}%</td></tr>
                    </table>
                    <hr style='margin: 10px 0; border: none; border-top: 1px solid #E9ECEF;'>
                    <table style='margin: 10px auto; text-align: left; color: #2C3E50;'>
                        <tr><td style='padding: 5px 10px;'><strong>Equipos de cómputo:</strong></td><td style='padding: 5px 10px;'>{stats.get('equipos_computo', 0)}</td></tr>
                        <tr><td style='padding: 5px 10px;'><strong>Info de personas:</strong></td><td style='padding: 5px 10px;'>{stats.get('info_personas', 0)}</td></tr>
                    </table>
                </div>
                
                <div style='background: #F0F8F0; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #C3E6CB;'>
                    <h3 style='color: #1E7E34; margin: 10px 0; font-weight: bold;'>📁 Archivos Generados</h3>
                    <p style='font-size: 12pt; margin: 5px; color: #2C3E50;'><strong>Archivo Limpio:</strong><br>
                    <code style='font-size: 10pt; background: #FFFFFF; padding: 3px 6px; border-radius: 3px; border: 1px solid #DDD;'>{Path(stats.get('archivo_origen', '')).name}</code></p>
                    <p style='font-size: 12pt; margin: 5px; color: #2C3E50;'><strong>Archivo Pulido:</strong><br>
                    <code style='font-size: 10pt; background: #FFFFFF; padding: 3px 6px; border-radius: 3px; border: 1px solid #DDD;'>{Path(pulido_path).name}</code></p>
                    <p style='font-size: 11pt; color: #495057; margin-top: 10px;'>
                    Ubicación: {Path(pulido_path).parent}</p>
                </div>
            </div>
        """)
        msg_box.exec()
    
    def _processing_finished(self, success: bool, message: str) -> None:
        """Maneja la finalización del procesamiento."""
        # Restaurar UI
        self._restore_ui_after_processing()
        
        if success:
            self.status_indicator.setText("🟢")
            self.status_message.setText("¡Procesamiento completado!")
            
            self.status_text.append(f"\n✅ COMPLETADO EXITOSAMENTE")
            self.status_text.append(f"   📁 Archivo guardado en:")
            self.status_text.append(f"   {message}")
            
            # Modal de éxito moderno con mejor contraste
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("✅ Éxito - CFE")
            msg_box.setIcon(QMessageBox.Icon.Information)
            msg_box.setText(f"""
                <div style='font-size: 14pt; text-align: center; color: #2C3E50;'>
                    <h2 style='color: #008E60; margin: 20px; font-weight: bold;'>🎉 ¡Archivo procesado!</h2>
                    <p style='margin: 15px; color: #2C3E50;'>El archivo ha sido limpiado exitosamente.</p>
                    <div style='background: #FFFFFF; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #E9ECEF;'>
                        <strong style='color: #2C3E50;'>📁 Ubicación:</strong><br>
                        <code style='font-size: 11pt; background: #F8F9FA; padding: 3px 6px; border-radius: 3px; border: 1px solid #DDD; color: #2C3E50;'>{message}</code>
                    </div>
                </div>
            """)
            msg_box.exec()
            
        else:
            self.status_indicator.setText("🔴")
            self.status_message.setText("Error en el procesamiento")
            
            self.status_text.append(f"\n❌ ERROR:")
            self.status_text.append(f"   {message}")
            
            # Modal de error moderno con mejor contraste
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("❌ Error - CFE")
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setText(f"""
                <div style='font-size: 14pt; text-align: center; color: #2C3E50;'>
                    <h2 style='color: #DC3545; margin: 20px; font-weight: bold;'>⚠️ Error de procesamiento</h2>
                    <p style='margin: 15px; color: #2C3E50;'>No se pudo procesar el archivo.</p>
                    <div style='background: #FFFFFF; padding: 15px; border-radius: 8px; margin: 15px; border: 1px solid #E9ECEF;'>
                        <strong style='color: #2C3E50;'>Detalles:</strong><br>
                        <code style='font-size: 11pt; background: #F8F9FA; padding: 3px 6px; border-radius: 3px; border: 1px solid #DDD; color: #721C24;'>{message}</code>
                    </div>
                </div>
            """)
            msg_box.exec()
    
    def _start_clean_with_polish_option(self, input_path: str, output_path: str) -> None:
        """Inicia el proceso de limpieza que preguntará si quiere pulir al final."""
        # Almacenar información para posible pulido posterior
        self.clean_with_polish_input_path = input_path
        self.is_clean_with_polish_mode = True
        
        # Configurar UI
        self.process_btn.setEnabled(False)
        self.cancel_btn.setEnabled(True)
        self.browse_btn.setEnabled(False)
        self.clear_btn.setEnabled(False)
        self.mode_completo_radio.setEnabled(False)
        self.mode_limpiar_y_pulir_radio.setEnabled(False)
        
        # Actualizar estado visual
        self.status_indicator.setText("🔄")
        self.status_message.setText("Procesando en modo LIMPIAR...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        
        self.status_text.append(f"\n🚀 INICIANDO LIMPIEZA:")
        self.status_text.append(f"   ⚙️ Modo: LIMPIAR")
        self.status_text.append(f"   📁 Entrada: {Path(input_path).name}")
        self.status_text.append(f"   📂 Desde: {Path(input_path).parent}")
        self.status_text.append(f"   📤 Salida: {Path(output_path).name}")
        
        # Iniciar procesamiento de limpieza
        self.processing_thread = threading.Thread(
            target=self.excel_processor.process_excel_file_worker,
            args=(input_path, output_path, MODO_LIMPIAR_COMPLETO, self.result_queue, self._progress_callback)
        )
        self.processing_thread.start()
        self.check_timer.start(100)
    
    def _start_clean_and_polish_automatic(self, input_path: str) -> None:
        """Inicia el proceso automático de limpiar y pulir."""
        # Almacenar información para el proceso automático
        self.clean_and_polish_input_path = input_path
        self.clean_file_path = None
        self.is_automatic_clean_and_polish = True
        
        # Configurar UI
        self.process_btn.setEnabled(False)
        self.cancel_btn.setEnabled(True)
        self.browse_btn.setEnabled(False)
        self.clear_btn.setEnabled(False)
        self.mode_completo_radio.setEnabled(False)
        self.mode_limpiar_y_pulir_radio.setEnabled(False)
        
        # Actualizar estado visual
        self.status_indicator.setText("🔄")
        self.status_message.setText("Iniciando proceso LIMPIAR Y PULIR...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        
        self.status_text.append(f"\n🚀 INICIANDO PROCESO LIMPIAR Y PULIR:")
        self.status_text.append(f"   📁 Archivo: {Path(input_path).name}")
        self.status_text.append(f"   📂 Desde: {Path(input_path).parent}")
        self.status_text.append(f"   📝 Paso 1: Limpieza inicial...")
        
        # Iniciar proceso de limpieza inicial
        self.processing_thread = threading.Thread(
            target=self._clean_and_polish_worker,
            args=(input_path,)
        )
        self.processing_thread.start()
        self.check_timer.start(100)
    
    def _clean_and_polish_worker(self, input_path: str) -> None:
        """Worker para el proceso automático de limpiar y pulir."""
        try:
            # PASO 1: LIMPIEZA
            limpio_path, _, stats = self.excel_processor.process_clean_and_polish(
                input_file_path=input_path,
                progress_callback=self._progress_callback,
                error_callback=lambda msg: self.result_queue.put(("error", msg))
            )
            
            if not limpio_path:
                self.result_queue.put(("error", "Error en la limpieza inicial"))
                return
            
            # Almacenar la ruta del archivo limpio para el pulido automático
            self.clean_file_path = limpio_path
            
            # Comunicar éxito de la limpieza inicial para continuar con pulido automático
            self.result_queue.put(("clean_completed_auto", limpio_path))
            
        except Exception as e:
            self.result_queue.put(("error", f"Error en el proceso de limpieza: {str(e)}"))


def main():
    """Función principal para ejecutar la aplicación."""
    app = QApplication(sys.argv)
    
    # Configurar aplicación
    app.setApplicationName(TITULO_APLICACION)
    app.setApplicationVersion("2.0.0")
    app.setOrganizationName("CFE")
    app.setOrganizationDomain("cfe.mx")
    
    # Crear y mostrar ventana principal
    window = ExcelCleanerMainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main() 