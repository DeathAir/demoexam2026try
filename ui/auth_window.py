import sys
import random
import asyncio
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtCore import QRect, Qt, QEvent
from PySide6.QtGui import QPixmap, QPainter, QColor, QPen
from sqlalchemy import select

from database import AsyncSessionLocal, async_engine
from models import User
from ui.generated.ui_autoriz import Ui_AutorizForm
from ui.user_window import UserWindow
from ui.admin_window import AdminWindow


class AuthWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AutorizForm()
        self.ui.setupUi(self)

        self.is_captcha_passed = False
        self.next_window = None

        self.setup_captcha()
        self.ui.labelPuzzle.installEventFilter(self)

        self.ui.pushButton_2.clicked.connect(self.check_login)
        self.ui.pushButton.clicked.connect(self.check_captcha)

    def setup_captcha(self):
        import os
        base = os.path.dirname(__file__)
        self.captcha_size = 100
        self.captcha_pieces = []
        for i in range(1, 5):
            p = QPixmap(os.path.join(base, "generated", f"{i}.png"))
            if p.isNull():
                p = QPixmap(100, 100)
                p.fill(QColor("#90caf9"))
            p = p.scaled(100, 100, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            self.captcha_pieces.append(p)

        self.board = [0, 1, 2, 3]
        while self.board == [0, 1, 2, 3]:
            random.shuffle(self.board)

        self.selected = None
        self.is_captcha_passed = False
        self.draw_captcha()

    def draw_captcha(self):
        s = self.captcha_size
        canvas = QPixmap(s * 2, s * 2)
        canvas.fill(QColor("white"))
        p = QPainter(canvas)

        for slot, idx in enumerate(self.board):
            p.drawPixmap((slot % 2) * s, (slot // 2) * s, self.captcha_pieces[idx])

        if self.selected is not None:
            c, r = self.selected % 2, self.selected // 2
            p.setPen(QPen(QColor(46, 125, 50), 4))
            p.drawRect(c * s + 2, r * s + 2, s - 4, s - 4)

        p.end()
        self.ui.labelPuzzle.setPixmap(canvas)

    def eventFilter(self, obj, event):
        if obj is self.ui.labelPuzzle and event.type() == QEvent.MouseButtonPress:
            if self.is_captcha_passed:
                return True
            pos = event.position().toPoint()
            s = self.captcha_size
            c, r = pos.x() // s, pos.y() // s
            if 0 <= c <= 1 and 0 <= r <= 1:
                slot = r * 2 + c
                if self.selected is None:
                    self.selected = slot
                elif self.selected == slot:
                    self.selected = None
                else:
                    a, b = self.selected, slot
                    self.board[a], self.board[b] = self.board[b], self.board[a]
                    self.selected = None
                    if self.board == [0, 1, 2, 3]:
                        self.is_captcha_passed = True
                        QMessageBox.information(self, "Капча", "Пазл собран верно!")
                self.draw_captcha()
            return True
        return super().eventFilter(obj, event)

    def check_captcha(self):
        QMessageBox.information(
            self, "Капча",
            "Капча уже пройдена!" if self.is_captcha_passed
            else "Кликните по всем 4 фрагментам, чтобы пройти капчу."
        )

    def check_login(self):
        login = self.ui.LoginLineEdit.text().strip()
        password = self.ui.PasswordLineEdit.text().strip()

        if not login or not password:
            QMessageBox.warning(self, "Ошибка ввода", "Поля 'Логин' и 'Пароль' обязательны!")
            return

        if not self.is_captcha_passed:
            QMessageBox.warning(self, "Капча", "Сначала пройдите капчу!")
            return

        try:
            role = asyncio.run(
                self._authenticate_user(login, password),
                loop_factory=asyncio.SelectorEventLoop
            )
            if role:
                self.open_next_window(role)
        except Exception as e:
            QMessageBox.critical(self, "Системная ошибка", f"Ошибка при запросе к БД:\n{e}")

    async def _authenticate_user(self, login: str, password: str):
        async with AsyncSessionLocal() as session:
            try:
                result = await session.execute(select(User).where(User.login == login))
                user = result.scalar_one_or_none()

                if not user:
                    QMessageBox.warning(self, "Ошибка авторизации",
                                        "Вы ввели неверный логин или пароль.")
                    return None

                if hasattr(user, 'is_blocked') and user.is_blocked:
                    QMessageBox.critical(self, "Доступ запрещён",
                                         "Вы заблокированы. Обратитесь к администратору.")
                    return None

                if user.password != password:
                    QMessageBox.warning(self, "Ошибка авторизации",
                                        "Вы ввели неверный логин или пароль.")
                    return None

                QMessageBox.information(self, "Успех", "Вы успешно авторизовались.")

                role_obj = getattr(user, 'role', None)
                role_value = role_obj.value if hasattr(role_obj, "value") else role_obj
                return "admin" if role_value == "admin" else "user"

            except Exception as e:
                QMessageBox.critical(self, "Ошибка БД", f"Произошла ошибка при работе с БД:\n{e}")
                return None
            finally:
                await async_engine.dispose()

    def open_next_window(self, role: str):
        if role == "admin":
            self.next_window = AdminWindow()
        else:
            login = self.ui.LoginLineEdit.text().strip()
            self.next_window = UserWindow(login)

        self.next_window.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AuthWindow()
    window.show()
    exit_code = app.exec()
    try:
        asyncio.run(
            async_engine.dispose(),
            loop_factory=asyncio.SelectorEventLoop
        )
    except Exception:
        pass
    sys.exit(exit_code)