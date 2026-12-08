import sys
import asyncio
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from sqlalchemy import select

# Импортируем вашу асинхронную фабрику сессий
from database import AsyncSessionLocal
from models import User
from ui.generated.ui_autoriz import Ui_AutorizForm


class AuthWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AutorizForm()
        self.ui.setupUi(self)

        self.is_captcha_passed = True  # Флаг капчи
        self.ui.pushButton_2.clicked.connect(self.check_login)
        self.ui.pushButton.clicked.connect(self.check_captcha)

    def check_login(self):
        login = self.ui.LoginLineEdit.text().strip()
        password = self.ui.PasswordLineEdit.text().strip()

        if not login or not password:
            QMessageBox.warning(self, "Ошибка ввода", "Поля 'Логин' и 'Пароль' обязательны!")
            return

        if not self.is_captcha_passed:
            QMessageBox.warning(self, "Капча", "Сначала соберите пазл!")
            return

        try:
            # Запускаем асинхронную функцию в отдельном цикле событий
            asyncio.run(self._authenticate_user(login, password))
        except Exception as e:
            QMessageBox.critical(self, "Системная ошибка", f"Ошибка при запросе к БД:\n{e}")

    async def _authenticate_user(self, login: str, password: str):
        # Создаем сессию через ваш AsyncSessionLocal
        async with AsyncSessionLocal() as session:
            try:
                # Используем select() и await для асинхронного запроса
                result = await session.execute(select(User).where(User.login == login))
                user = result.scalar_one_or_none()

                if not user:
                    QMessageBox.warning(self, "Ошибка авторизации",
                                        "Вы ввели неверный логин или пароль. "
                                        "Пожалуйста, проверьте ещё раз введенные данные.")
                    return

                if hasattr(user, 'is_blocked') and user.is_blocked:
                    QMessageBox.critical(self, "Доступ запрещён",
                                         "Вы заблокированы. Обратитесь к администратору.")
                    return

                if user.password != password:
                    QMessageBox.warning(self, "Ошибка авторизации",
                                        "Вы ввели неверный логин или пароль. "
                                        "Пожалуйста, проверьте ещё раз введенные данные.")
                    return

                # Успешный вход
                QMessageBox.information(self, "Успех", "Вы успешно авторизовались.")

                if hasattr(user, 'role') and user.role == "Администратор":
                    print("Вход для администратора")
                    # self.open_admin_panel()
                else:
                    print("Вход для пользователя")
                    # self.open_user_panel()

            except Exception as e:
                QMessageBox.critical(self, "Ошибка БД", f"Произошла ошибка при работе с БД:\n{e}")

    def check_captcha(self):
        QMessageBox.information(self, "Капча", "Капча пройдена (заглушка)!")
        self.is_captcha_passed = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AuthWindow()
    window.show()
    sys.exit(app.exec())