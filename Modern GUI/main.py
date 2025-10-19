import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QListWidget, 
                             QTextEdit, QListWidgetItem, QFrame)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QFont, QColor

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
                text: "Stop";
            }
        """)
        self.toggle_btn.setCheckable(True)
        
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

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bot andhooves")
        self.setMinimumSize(900, 600)
        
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
        
        # Module list container
        module_container = QVBoxLayout()
        module_container.setSpacing(15)
        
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
        
        module_container.addWidget(section_title)
        
        for name, desc in modules:
            module = ModulePanel(name, desc)
            module_container.addWidget(module)
        
        module_container.addStretch()
        
        # Add widgets to content layout
        content_layout.addWidget(header)
        content_layout.addLayout(module_container)
        
        # Add sidebar and content area to main layout
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(content_area)
        
        # Set window style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #121212;
                color: #e0e0e0;
            }
            QScrollBar:vertical {
                border: none;
                background: #1a1a1a;
                width: 10px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #3a3a3a;
                min-height: 20px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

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
