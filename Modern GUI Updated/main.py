import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QListWidget, 
                             QTextEdit, QListWidgetItem, QFrame, QScrollArea)
from PySide6.QtCore import Qt, QSize, QTimer
from PySide6.QtGui import QIcon, QFont, QColor, QTextCursor

class ModulePanel(QFrame):
    def __init__(self, name, description, parent=None):
        super().__init__(parent)
        self.setObjectName("modulePanel")
        self.setFixedHeight(80)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(15)
        
        # Module icon
        self.icon_label = QLabel()
        self.icon_label.setFixedSize(40, 40)
        self.icon_label.setStyleSheet("""
            background-color: #2a2a2a;
            border-radius: 20px;
            border: 1px solid #3a3a3a;
        """)
        
        # Text container
        text_container = QVBoxLayout()
        text_container.setSpacing(2)
        text_container.setSpacing(2)
        
        self.name_label = QLabel(name)
        self.name_label.setStyleSheet("color: #e0e0e0; font-size: 14px; font-weight: 500;")
        
        self.desc_label = QLabel(description)
        self.desc_label.setStyleSheet("color: #888888; font-size: 12px;")
        
        text_container.addWidget(self.name_label)
        text_container.addWidget(self.desc_label)
        text_container.addStretch()
        
        # Buttons container
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        self.configure_btn = QPushButton("Configure")
        self.configure_btn.setFixedSize(80, 30)
        self.configure_btn.setStyleSheet("""
            QPushButton {
                background-color: #2a2a2a;
                color: #e0e0e0;
                border: 1px solid #3a3a3a;
                border-radius: 4px;
                padding: 5px 10px;
            }
            QPushButton:hover {
                background-color: #333333;
            }
        """)
        
        self.toggle_btn = QPushButton("Start")
        self.toggle_btn.setFixedSize(80, 30)
        self.toggle_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 5px 10px;
            }
            QPushButton:checked {
                background-color: #f44336;
            }
            QPushButton:checked::text {
                content: "Stop";
            }
        """)
        self.toggle_btn.setCheckable(True)
        # Update button text based on state
        self.toggle_btn.toggled.connect(lambda checked: self.toggle_btn.setText("Stop" if checked else "Start"))
        
        buttons_layout.addWidget(self.configure_btn)
        buttons_layout.addWidget(self.toggle_btn)
        
        # Add widgets to main layout
        layout.addWidget(self.icon_label)
        layout.addLayout(text_container, 1)
        layout.addLayout(buttons_layout)
        
        self.setStyleSheet("""
            QFrame#modulePanel {
                background-color: #1e1e1e;
                border-radius: 8px;
                border: 1px solid #2a2a2a;
            }
            QFrame#modulePanel:hover {
                background-color: #252525;
            }
        """)

class LogOutput(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setStyleSheet("""
            QTextEdit {
                background-color: #1a1a1a;
                color: #e0e0e0;
                border: 1px solid #2a2a2a;
                border-radius: 4px;
                padding: 8px;
                font-family: 'Consolas', monospace;
                font-size: 11px;
            }
        """)
    
    def append(self, text):
        self.moveCursor(QTextCursor.End)
        self.insertPlainText(text + '\n')
        self.ensureCursorVisible()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bot andhooves")
        self.setMinimumSize(900, 600)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #121212;
                color: #e0e0e0;
            }
            QScrollBar:vertical {
                border: none;
                background: #1a1a1a;
                width: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #3a3a3a;
                min-height: 20px;
                border-radius: 4px;
            }
            QScrollBar::add-line:vertical, 
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left sidebar
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(70)
        self.sidebar.setStyleSheet("""
            background-color: #1a1a1a;
            border-right: 1px solid #2a2a2a;
        """)
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 20)
        sidebar_layout.setSpacing(15)
        sidebar_layout.setAlignment(Qt.AlignTop | Qt.AlignCenter)
        
        # Add sidebar icons (simplified)
        for i in range(5):
            icon = QLabel()
            icon.setFixedSize(40, 40)
            icon.setStyleSheet("""
                background-color: #2a2a2a;
                border-radius: 20px;
                border: 1px solid #3a3a3a;
            """)
            sidebar_layout.addWidget(icon)
        
        # Add help icon at the bottom
        help_icon = QLabel()
        help_icon.setFixedSize(40, 40)
        help_icon.setStyleSheet("""
            background-color: #2a2a2a;
            border-radius: 20px;
            border: 1px solid #3a3a3a;
        """)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(help_icon)
        
        # Right content area
        content_area = QWidget()
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(20)
        
        # Header
        header = QWidget()
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        
        title = QLabel("Precarloouns")
        title.setStyleSheet("""
            color: #e0e0e0;
            font-size: 20px;
            font-weight: 600;
        """)
        
        header_icons = QHBoxLayout()
        for i in range(3):
            icon = QLabel()
            icon.setFixedSize(30, 30)
            icon.setStyleSheet("""
                background-color: #2a2a2a;
                border-radius: 15px;
                border: 1px solid #3a3a3a;
            """)
            header_icons.addWidget(icon)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addLayout(header_icons)
        
        # Create scroll area for modules
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        
        # Container widget for modules
        modules_widget = QWidget()
        modules_layout = QVBoxLayout(modules_widget)
        modules_layout.setContentsMargins(0, 0, 10, 0)  # Right padding for scrollbar
        modules_layout.setSpacing(15)
        
        # Module list container
        section_title = QLabel("Froplleecatin >")
        section_title.setStyleSheet("""
            color: #888888;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        """)
        
        # Add sample modules
        modules = [
            ("Thry ae Holon", "Drangr exrivy"),
            ("Resley Lecritian", "Vibegr exrivr"),
            ("Trancend", "Trancend description"),
        ]
        
        modules_layout.addWidget(section_title)
        
        for name, desc in modules:
            module = ModulePanel(name, desc)
            modules_layout.addWidget(module)
        
        modules_layout.addStretch()
        
        # Set up scroll area
        scroll.setWidget(modules_widget)
        
        # Log output area
        log_output = LogOutput()
        log_output.setMinimumHeight(150)
        log_output.setMaximumHeight(200)
        
        # Add sample log messages
        QTimer.singleShot(1000, lambda: log_output.append("System: Bot initialized"))
        QTimer.singleShot(1500, lambda: log_output.append("Module Manager: Loaded 3 modules"))
        QTimer.singleShot(2000, lambda: log_output.append("Ready"))
        
        # Add widgets to content layout
        content_layout.addWidget(header)
        content_layout.addWidget(scroll, 1)  # Takes remaining space
        content_layout.addWidget(log_output)
        
        # Add sidebar and content area to main layout
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(content_area)
        
        # Connect module buttons to log output
        for i in range(modules_layout.count()):
            widget = modules_layout.itemAt(i).widget()
            if isinstance(widget, ModulePanel):
                widget.toggle_btn.toggled.connect(
                    lambda checked, name=widget.name_label.text():
                        log_output.append(f"{'Started' if checked else 'Stopped'} module: {name}")
                )
                widget.configure_btn.clicked.connect(
                    lambda checked, name=widget.name_label.text():
                        log_output.append(f"Configure module: {name}")
                )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    
    # Set application font
    font = QFont("Segoe UI", 9)
    app.setFont(font)
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
