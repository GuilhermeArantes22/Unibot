from qt_core import *
from Interface.Windows.main_window.mainwindow import UI_main_window
from Scripts.LLM.llmmain import *
import sys
import os

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #setup main window
        self.ui = UI_main_window()
        self.ui.setup_ui(self)
        self.setFixedSize(800, 600)



        self.ui.send_button.clicked.connect(self.send_message)
        self.ui.text_input.returnPressed.connect(self.send_message)
        self.show()

    def send_message(self):
        global mensagem
        mensagem = self.ui.text_input.text()
        if not mensagem.strip():
            return

        self.add_user_message(mensagem.strip())
        self.add_bot_message(mensagem.strip())
        self.ui.text_input.clear()

    def add_user_message(self, message):
        bubble = QLabel(message)
        bubble.setWordWrap(True)
        bubble.setMaximumWidth(520)
        bubble.setStyleSheet("""
            QLabel {
                background-color: #2D8CFF;
                color: white;
                border-radius: 14px;
                padding: 10px 14px;
                font-size: 14px;
            }
        """)

        row = QHBoxLayout()
        row.addStretch()
        row.addWidget(bubble)

        self.ui.messages_layout.insertLayout(self.ui.messages_layout.count() - 1, row)

        QTimer.singleShot(
            0,
            lambda: self.ui.chat_scroll.verticalScrollBar().setValue(
                self.ui.chat_scroll.verticalScrollBar().maximum()
            ),
        )

    
    def add_bot_message(self, mensagem):
        resposta = gerar_resposta(mensagem)
        bubble = QLabel(resposta)
        print(resposta)
        bubble.setWordWrap(True)
        bubble.setMaximumWidth(520)
        bubble.setStyleSheet("""
            QLabel {
                background-color: #19307B;
                color: white;
                border-radius: 14px;
                padding: 10px 14px;
                font-size: 14px;
            }
        """)

        row = QHBoxLayout()
        row.addWidget(bubble)
        row.addStretch()

        self.ui.messages_layout.insertLayout(self.ui.messages_layout.count() - 1, row)

        QTimer.singleShot(
            0,
            lambda: self.ui.chat_scroll.verticalScrollBar().setValue(
                self.ui.chat_scroll.verticalScrollBar().maximum()
            ),
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())
