import sys
import re
from PyQt5.QtWidgets import(
    QWidget, QLineEdit, QPushButton, QVBoxLayout, QApplication, QLabel
)
from pyqtcaptcha import Captcha, CaptchaDifficulty
from PyQt5.QtCore import Qt
from qtwidgets import PasswordEdit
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
        self.surname.setPlaceholderText("enter your surname...")
        self.username = QLineEdit()
        self.username.setReadOnly(True)
        self.username.hide()
        self.username.setPlaceholderText("Generated username")

        #self.username = QLineEdit()
        #self.username.setPlaceholderText("enter username...")
        """
        roca momxmarebeli sheiyvans saxelsa da gvars, gamochndeba axali box romelshic avtomaturad ikneba 
        momxmareblis saxeli da gvari
        """
        self.mail = QLineEdit()
        self.mail.setPlaceholderText("enter gmail...")
        #self.password = QLineEdit()
        #self.password.setEchoMode(QLineEdit.EchoMode.Password)
        #self.password.setPlaceholderText("enter password...")
        """
        pyqt6shi davwerdi setechomodeti xolo visibilitys Qacion, setcheckability, addaction, da shemdeg funqcias 
        romelsac triggered-it davukavshirebdi icons
        """
        self.captcha = Captcha()
        self.captcha.setDifficulty(CaptchaDifficulty.MEDIUM)
        self.captcha.setFixedSize(130, 40)
        self.submit_btn = QPushButton("Submit")
        self.password = PasswordEdit() 
        self.password.setPlaceholderText("enter password...")
        self.password_validation = QLabel("")
        self.password_strength = QLabel("WEAK")
       # self.submit_btn.clicked.connect(self.submit)


        mainLayout = QVBoxLayout()
        mainLayout.addWidget(self.mainText)
        mainLayout.addWidget(self.name)
        mainLayout.addWidget(self.surname)
        mainLayout.addWidget(self.username)
        mainLayout.addWidget(self.mail)
        mainLayout.addWidget(self.password)
        mainLayout.addWidget(self.password_validation)
        mainLayout.addWidget(self.password_strength)
        mainLayout.addWidget(self.captcha, alignment=Qt.AlignmentFlag.AlignCenter)
        mainLayout.addWidget(self.submit_btn)
        self.setLayout(mainLayout)

        #aq vwer surnames sheqnas
        self.name.textChanged.connect(self.generated_username)
        self.surname.textChanged.connect(self.generated_username)
        self.password.textChanged.connect(self.validate_password)
        

    #aq vwer generated surnames funqcias
    def generated_username(self):
        name = self.name.text().strip().lower()
        surname = self.surname.text().strip().lower()
        if name and surname:
            userName = name+"_"+surname
            self.username.setText(userName)
            self.username.show()
        else:
            self.username.clear()
            self.username.hide()
    """def submit(self):
        if self.captcha.isPassed():
            print("Registration succesful!")
        else:
            print("Registration unnsuccesful")
    """
    def validate_password(self):
        password = self.password.text()
        isValid, message, strength = self.check_password(password)
        self.password_strength.setText(message)
        self.update_strength_label(strength)
    
    def check_password(self, password):
        """
        Validates password strength.  Returns (is_valid, message, strength).
        """
        strength = 0
        if len(password) >= 8:
            strength += 1
        else:
            return False, "Password must be at least 8 characters.", 0

        if re.search("[A-Z]", password):
            strength += 1
        else:
            return False, "Password must contain an uppercase letter.", 0

        if re.search("[a-z]", password):
            strength += 1
        else:
            return False, "Password must contain a lowercase letter.", 0

        if re.search("[0-9]", password):
            strength += 1
        else:
            return False, "Password must contain a digit.", 0

        if re.search("[!@#$%^&*]", password):
            strength += 1
        else:
            return False, "Password must contain a special character.", 0

        return True, "", strength  # Valid password and return strength

    def update_strength_label(self, strength):
        if strength == 0:
            self.password_strength.setText("Strength: Very Weak")
            self.password_strength.setStyleSheet("color: red;")
        elif strength == 1:
            self.password_strength.setText("Strength: Weak")
            self.password_strength.setStyleSheet("color: red;")
        elif strength <= 3:
            self.password_strength.setText("Strength: Moderate")
            self.password_strength.setStyleSheet("color: orange;")
        else:
            self.password_strength.setText("Strength: Strong")
            self.password_strength.setStyleSheet("color: green;")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window=loginForm()
    window.show()
    sys.exit(app.exec())