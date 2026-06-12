from pathlib import Path

from qt_core import *


BASE_DIR = Path(__file__).resolve().parents[3]


class UI_main_window(object):
    def setup_ui(self, parent):
        self.parent = parent

        if not self.parent.objectName():
            self.parent.setObjectName("main_window")

        self._setup_window()
        self._create_central_frame()
        self._create_main_layout()
        self._create_logo()
        self._create_chat_area()
        self._create_input_area()
        self._mount_widgets()

        self.parent.setCentralWidget(self.parent.central_frame)

    def _setup_window(self):
        self.parent.setWindowTitle("UniBot - chat")
        self.parent.resize(800, 600)
        self.parent.setMinimumSize(800, 600)

    def _create_central_frame(self):
        self.parent.central_frame = QFrame()
        self.parent.central_frame.setStyleSheet("background-color: #0A071B;")

    def _create_main_layout(self):
        self.main_layout = QVBoxLayout(self.parent.central_frame)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(10)

    def _create_logo(self):
        self.logo = QLabel()
        logo_path = BASE_DIR / "Interface" / "Windows" / "main_window" / "Pictures" / "whitelogo.png"
        self.logo.setPixmap(QPixmap(str(logo_path)))
        self.logo.setFixedHeight(29)
        self.logo.setFixedWidth(124)

    def _create_chat_area(self):
        self.chatplace = QFrame()
        self.chatplace.setStyleSheet("background-color: #121A32; border-radius: 8px;")
        self.chatplace.setFixedHeight(468)
        self.chatplace.setFixedWidth(778)

        self.chatplace_layout = QVBoxLayout(self.chatplace)
        self.chatplace_layout.setContentsMargins(0, 0, 0, 0)

        self.chat_scroll = QScrollArea(self.chatplace)
        self.chat_scroll.setWidgetResizable(True)
        self.chat_scroll.setFrameShape(QFrame.NoFrame)
        self.chat_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.chat_scroll.setStyleSheet("""
            QScrollArea {
                background-color: transparent;
                border: none;
            }
            QScrollBar:vertical {
                background: #121A32;
                width: 10px;
                margin: 4px;
            }
            QScrollBar::handle:vertical {
                background: #2B355A;
                border-radius: 5px;
                min-height: 25px;
            }
        """)

        self.chat_container = QWidget()
        self.chat_container.setStyleSheet("background-color: transparent;")

        self.messages_layout = QVBoxLayout(self.chat_container)
        self.messages_layout.setContentsMargins(12, 12, 12, 12)
        self.messages_layout.setSpacing(10)
        self.messages_layout.addStretch()

        self.chat_scroll.setWidget(self.chat_container)
        self.chatplace_layout.addWidget(self.chat_scroll)

    def _create_input_area(self):
        self.textplace = QFrame()
        self.textplace.setFixedHeight(59)
        self.textplace.setFixedWidth(778)
        self.textplace.setStyleSheet("""
            background-color: #272C3F;
            color: white;
            border-radius: 8px;
        """)

        self.text_input = QLineEdit(self.textplace)
        self.text_input.setPlaceholderText("Digite sua mensagem aqui...")
        self.text_input.setFixedHeight(38)
        self.text_input.setFixedWidth(710)
        self.text_input.setStyleSheet("""
            QLineEdit {
                background-color: #272C3F;
                color: white;
                border-radius: 8px;
                padding-left: 10px;
                font-size: 18px;
            }
        """)

        self.send_button = QPushButton(self.textplace)
        self.send_button.setFixedSize(38, 38)
        self.send_button.setIconSize(QSize(38, 38))
        icon_path = BASE_DIR / "Interface" / "Windows" / "main_window" / "Pictures" / "sendicon.png"
        self.send_button.setIcon(QIcon(str(icon_path)))
        self.send_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
        """)

        self.textplace_layout = QHBoxLayout(self.textplace)
        self.textplace_layout.addWidget(self.text_input)
        self.textplace_layout.addWidget(self.send_button)
        self.textplace_layout.addStretch()

    def _mount_widgets(self):
        self.main_layout.addWidget(self.logo, alignment=Qt.AlignTop | Qt.AlignHCenter)
        self.main_layout.addWidget(self.chatplace, alignment=Qt.AlignTop | Qt.AlignHCenter)
        self.main_layout.addStretch()
        self.main_layout.addWidget(self.textplace, alignment=Qt.AlignBottom | Qt.AlignHCenter)
