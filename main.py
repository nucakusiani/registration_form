import sys
from PyQt6.QtWidgets import(
    QWidget, QLineEdit, QPushButton, QVBoxLayout, QApplication, QLabel, QCheckBox
)
from PyQt6.QtCore import Qt
#making a simple login form

class loginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Registration Form")
        self.resize(400, 300)
        self.setup_ui()

    def setup_ui(self):
        self.mainText=QLabel("Registration Form")
        self.mainText.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.name=QLineEdit()
        self.name.setPlaceholderText("enter your name...")
        self.surname = QLineEdit()
        self.surname.setPlaceholderText("enter your username...")
        self.username = QLineEdit()
        self.username.setPlaceholderText("enter username...")
        self.mail = QLineEdit()
        self.mail.setPlaceholderText("enter gmail...")
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setPlaceholderText("enter password...")
        self.captcha=QCheckBox("i'm not a robot")
        
        mainLayout = QVBoxLayout()
        mainLayout.addWidget(self.mainText)
        mainLayout.addWidget(self.name)
        mainLayout.addWidget(self.surname)
        mainLayout.addWidget(self.username)
        mainLayout.addWidget(self.mail)
        mainLayout.addWidget(self.password)
        mainLayout.addWidget(self.captcha, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setLayout(mainLayout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window=loginForm()
    window.show()
    sys.exit(app.exec())

