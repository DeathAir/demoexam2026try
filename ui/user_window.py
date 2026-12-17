import psycopg
from PySide6.QtCore import QRect
from PySide6.QtWidgets import (
    QMainWindow, QPushButton, QInputDialog, QLineEdit, QMessageBox
)
from ui.generated.ui_userform import Ui_UserForm


class UserWindow(QMainWindow):
    def __init__(self, login: str = "user"):
        super().__init__()
        self.ui = Ui_UserForm()
        self.ui.setupUi(self)

        self.login = login

        # Обновляем приветствие с реальным логином
        self.ui.label.setText(
            f"<html><head/><body>"
            f"<p>Добро пожаловать, {self.login}!</p>"
            f"<p>Вы вошли как Пользователь</p>"
            f"</body></html>"
        )

        # Создаём кнопку "Сменить пароль" рядом с "Выйти"
        self.pushButtonChangePassword = QPushButton("Сменить пароль", self)
        self.pushButtonChangePassword.setObjectName("pushButtonChangePassword")
        self.pushButtonChangePassword.setGeometry(QRect(230, 230, 141, 61))
        self.pushButtonChangePassword.setFont(self.ui.label.font())

        # Привязка кнопок
        self.pushButtonChangePassword.clicked.connect(self.change_password)
        self.ui.pushButtonLogout.clicked.connect(self.logout)

    def change_password(self):
        old_password, ok = QInputDialog.getText(
            self, "Смена пароля", "Введите текущий пароль:", QLineEdit.Password
        )
        if not ok or not old_password.strip():
            return

        new_password, ok = QInputDialog.getText(
            self, "Смена пароля", "Введите новый пароль:", QLineEdit.Password
        )
        if not ok or not new_password.strip():
            return

        if len(new_password.strip()) < 4:
            QMessageBox.warning(self, "Ошибка", "Пароль должен быть не короче 4 символов.")
            return

        try:
            with psycopg.connect(
                host="localhost",
                port=5432,
                dbname="furniture_db",
                user="postgres",
                password="postgres"
            ) as conn:
                with conn.cursor() as cur:
                    # Проверяем текущий пароль пользователя
                    cur.execute(
                        "SELECT password FROM users WHERE login = %s",
                        (self.login,)
                    )
                    row = cur.fetchone()

                    if not row or row[0] != old_password.strip():
                        QMessageBox.warning(self, "Ошибка", "Неверный текущий пароль.")
                        return

                    # Обновляем пароль
                    cur.execute(
                        """
                        UPDATE users
                        SET password = %s,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE login = %s
                        """,
                        (new_password.strip(), self.login)
                    )
                conn.commit()

            QMessageBox.information(self, "Успех", "Пароль успешно изменён.")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка БД", f"Не удалось изменить пароль:\n{e}")

    def logout(self):
        # Локальный импорт, чтобы избежать циклической зависимости
        from ui.auth_window import AuthWindow

        self.auth_window = AuthWindow()
        self.auth_window.show()
        self.close()