import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QTextEdit,
    QLineEdit, QPushButton, QListWidget,
    QLabel, QFormLayout, QStackedWidget,
    QMessageBox
)
from PySide6.QtCore import Slot, Signal, Qt

# --- НОВА КОЛЬОРОВА ПАЛІТРА (QSS) ---
# #121F30 - Основний фон
# #1B3751 - Вторинний фон (поля вводу)
# #30B795 - Акцент (кнопки)
# #E0E0E0 - Текст (Додано для читабельності)
# -------------------------------------
QSS_STYLE = """
/* Загальний стиль для всіх віджетів */
QWidget {
    background-color: #121F30;
    color: #E0E0E0;
    font-family: Arial, sans-serif;
    font-size: 14px;
}

/* Окремо для головних вікон, щоб уникнути багів */
QMainWindow, QStackedWidget {
    background-color: #121F30;
}

/* Текст для лейблів (напр. "Логін:", "Пароль:") */
QLabel {
    color: #E0E0E0;
    padding-top: 5px; /* Невеликий відступ */
}

/* Поля вводу, чат-історія та список контактів */
QLineEdit, QTextEdit, QListWidget {
    background-color: #1B3751; /* Вторинний фон */
    color: #E0E0E0;
    border: 1px solid #30B795; /* Рамка кольору акценту */
    border-radius: 4px;
    padding: 5px;
}

/* Ефект при виборі поля вводу */
QLineEdit:focus, QTextEdit:focus {
    border: 1px solid #FFFFFF; /* Біла рамка при фокусі */
}

/* Забираємо яскраву рамку у вікна історії чату */
QTextEdit[readOnly="true"] {
    border-color: #1B3751;
}

/* Елементи списку контактів */
QListWidget::item {
    padding: 6px;
}
QListWidget::item:selected {
    background-color: #30B795; /* Фон акценту */
    color: #121F30; /* Темний текст */
}

/* Головні кнопки */
QPushButton {
    background-color: #30B795;
    color: #121F30; /* Темний текст на яскравій кнопці */
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
}

/* Ефект при наведенні */
QPushButton:hover {
    background-color: #38D3A8; /* Трохи світліший */
}

/* Ефект при натисканні */
QPushButton:pressed {
    background-color: #2BA080; /* Трохи темніший */
}

/*
   Окремий стиль для кнопок "Створити акаунт" / "Вже є акаунт?".
   Ми робимо їх схожими на посилання.
   Це працює завдяки 'setObjectName' у коді.
*/
QPushButton#goto_button {
    background-color: transparent; /* Прозорий фон */
    color: #30B795;
    font-weight: normal;
    text-decoration: underline;
}
QPushButton#goto_button:hover {
    color: #38D3A8;
}

"""


# --- Сторiнка 1: Екран Логіну ---

class LoginWidget(QWidget):
    login_successful = Signal()
    go_to_signup = Signal()

    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(50, 50, 50, 50) # Додамо відступи
        
        form_layout = QFormLayout()
        
        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        form_layout.addRow("Логін:", self.username_input)
        form_layout.addRow("Пароль:", self.password_input)
        
        self.login_button = QPushButton("Увійти")
        self.goto_signup_button = QPushButton("Створити акаунт")
        # НОВЕ: Додаємо ID для QSS
        self.goto_signup_button.setObjectName("goto_button") 

        layout.addLayout(form_layout)
        layout.addWidget(self.login_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.goto_signup_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setLayout(layout)
        
        self.login_button.clicked.connect(self.on_login_clicked)
        self.goto_signup_button.clicked.connect(self.go_to_signup)

    @Slot()
    def on_login_clicked(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if username and password:
            print(f"Спроба входу з логіном: {username}")
            self.login_successful.emit()
        else:
            QMessageBox.warning(self, "Помилка", "Будь ласка, введіть логін та пароль.")

# --- Сторiнка 2: Екран Реєстрації ---

class SignUpWidget(QWidget):
    signup_successful = Signal()
    go_to_login = Signal()

    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(50, 50, 50, 50)
        
        form_layout = QFormLayout()
        
        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setEchoMode(QLineEdit.EchoMode.Password)

        form_layout.addRow("Вигадайте логін:", self.username_input)
        form_layout.addRow("Вигадайте пароль:", self.password_input)
        form_layout.addRow("Підтвердіть пароль:", self.confirm_password_input)
        
        self.signup_button = QPushButton("Зареєструватися")
        self.goto_login_button = QPushButton("Вже є акаунт? Увійти")
        # НОВЕ: Додаємо ID для QSS
        self.goto_login_button.setObjectName("goto_button")

        layout.addLayout(form_layout)
        layout.addWidget(self.signup_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.goto_login_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setLayout(layout)
        
        self.signup_button.clicked.connect(self.on_signup_clicked)
        self.goto_login_button.clicked.connect(self.go_to_login)

    @Slot()
    def on_signup_clicked(self):
        username = self.username_input.text()
        password = self.password_input.text()
        confirm = self.confirm_password_input.text()

        if not username or not password:
            QMessageBox.warning(self, "Помилка", "Поля не можуть бути порожніми.")
            return

        if password != confirm:
            QMessageBox.warning(self, "Помилка", "Паролі не збігаються.")
            return
        
        print(f"Створення акаунту для: {username}")
        self.signup_successful.emit()

# --- Сторiнка 3: Головний екран чату ---

class ChatClientWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QHBoxLayout(self)

        self.contact_list = QListWidget()
        self.contact_list.addItems(["groupmain", "petrosya", "polinux", "irinus", "igoronya"])
        self.contact_list.setMaximumWidth(180) # Трохи ширше
        main_layout.addWidget(self.contact_list)

        chat_layout = QVBoxLayout()
        
        self.message_area = QTextEdit()
        self.message_area.setReadOnly(True)
        chat_layout.addWidget(self.message_area)

        input_layout = QHBoxLayout()
        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText("Введіть ваше повідомлення...")
        self.send_button = QPushButton("Відправити")

        input_layout.addWidget(self.message_input)
        input_layout.addWidget(self.send_button)
        
        chat_layout.addLayout(input_layout)
        main_layout.addLayout(chat_layout)

        self.send_button.clicked.connect(self.on_send_message)
        self.message_input.returnPressed.connect(self.on_send_message)

        self.message_area.append("Ви увійшли до чату!")

    @Slot()
    def on_send_message(self):
        message_text = self.message_input.text().strip()
        if message_text:
            self.add_message_to_chat(f"Я: {message_text}")
            self.message_input.clear()

    def add_message_to_chat(self, message):
        self.message_area.append(message)


# --- Головний Контролер (який керує сторінками) ---

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Мій Супер-Чат")
        self.setGeometry(100, 100, 700, 500)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_page = LoginWidget()
        self.signup_page = SignUpWidget()
        self.chat_page = ChatClientWindow() 

        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.signup_page)
        self.stack.addWidget(self.chat_page)

        self.login_page.login_successful.connect(self.show_chat)
        self.login_page.go_to_signup.connect(self.show_signup)
        
        self.signup_page.signup_successful.connect(self.show_chat)
        self.signup_page.go_to_login.connect(self.show_login)

        self.show_login()

    @Slot()
    def show_login(self):
        self.setWindowTitle("Вхід - Мій Супер-Чат")
        self.stack.setCurrentWidget(self.login_page)
        self.setFixedSize(450, 300) # Фіксований розмір для логіну

    @Slot()
    def show_signup(self):
        self.setWindowTitle("Реєстрація - Мій Супер-Чат")
        self.stack.setCurrentWidget(self.signup_page)
        self.setFixedSize(450, 350) # Трохи вище для реєстрації

    @Slot()
    def show_chat(self):
        self.setWindowTitle("Мій Супер-Чат")
        self.stack.setCurrentWidget(self.chat_page)
        # Повертаємо нормальний розмір чату
        self.setMinimumSize(600, 400) # Мінімальний
        self.resize(700, 500)
        self.setFixedSize(QApplication.primaryScreen().availableGeometry().size() * 0.8) # Обмеження
        self.setFixedSize(700, 500) # Повертаємо можливість змінювати розмір

# --- Точка входу в програму ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # *** ОСЬ ТУТ МИ ЗАСТОСОВУЄМО СТИЛЬ ***
    app.setStyleSheet(QSS_STYLE)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())