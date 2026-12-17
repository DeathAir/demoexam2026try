import psycopg
from PySide6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QMessageBox,
    QInputDialog, QAbstractItemView
)
from ui.generated.ui_adminform import Ui_AdminPanel


class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AdminPanel()
        self.ui.setupUi(self)

        # Настройка таблицы
        self.ui.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)

        # Если в .ui ещё 4 колонки — принудительно ставим 5
        self.ui.tableWidget.setColumnCount(5)
        self.ui.tableWidget.setHorizontalHeaderLabels(
            ["id", "login", "password", "role", "status"]
        )


        self.db = None
        self.connect_db()


        self.ui.pushButtonRefresh.clicked.connect(self.load_users)
        self.ui.pushButtonAddUser.clicked.connect(self.add_user)
        self.ui.pushButtonEditUser.clicked.connect(self.toggle_user_status)


        self.load_users()

    def connect_db(self):
        try:
            self.db = psycopg.connect(
                host="localhost",
                port=5432,
                dbname="furniture_db",
                user="postgres",
                password="postgres"
            )
        except Exception as e:
            QMessageBox.critical(self, "Ошибка БД", f"Не удалось подключиться:\n{e}")

    def load_users(self):
        if not self.db:
            return

        try:
            with self.db.cursor() as cur:
                cur.execute(
                    "SELECT id, login, password, role, is_active FROM users ORDER BY id"
                )
                rows = cur.fetchall()

            self.ui.tableWidget.setRowCount(0)
            for row_idx, row_data in enumerate(rows):
                self.ui.tableWidget.insertRow(row_idx)
                for col_idx, value in enumerate(row_data):
                    self.ui.tableWidget.setItem(
                        row_idx, col_idx, QTableWidgetItem(str(value))
                    )
        except Exception as e:
            QMessageBox.warning(self, "Ошибка запроса", str(e))

    def add_user(self):
        if not self.db:
            return

        login, ok = QInputDialog.getText(self, "Добавить", "Логин:")
        if not ok or not login.strip():
            return

        password, ok = QInputDialog.getText(self, "Добавить", "Пароль:")
        if not ok or not password.strip():
            return

        role, ok = QInputDialog.getText(
            self, "Добавить", "Роль (например, admin/user):", text="user"
        )
        if not ok:
            return

        try:
            with self.db.cursor() as cur:
                cur.execute(
                    "INSERT INTO users (login, password, role, is_active) "
                    "VALUES (%s, %s, %s, %s)",
                    (
                        login.strip(),
                        password.strip(),
                        role.strip() or "user",
                        "active"  # если is_active типа BOOLEAN — передавайте True
                    )
                )
            self.db.commit()
            self.load_users()
        except Exception as e:
            self.db.rollback()
            QMessageBox.warning(self, "Ошибка добавления", str(e))

    def toggle_user_status(self):
        if not self.db:
            return

        selected_row = self.ui.tableWidget.currentRow()
        if selected_row < 0:
            QMessageBox.information(self, "Внимание", "Выберите пользователя в таблице.")
            return

        user_id = self.ui.tableWidget.item(selected_row, 0).text()
        # Статус теперь в колонке 4 (индексация с нуля)
        current_status = self.ui.tableWidget.item(selected_row, 4).text()

        new_status = "blocked" if current_status == "active" else "active"

        try:
            with self.db.cursor() as cur:
                cur.execute(
                    "UPDATE users SET is_active = %s WHERE id = %s",
                    (new_status, int(user_id))
                )
            self.db.commit()
            self.load_users()
        except Exception as e:
            self.db.rollback()
            QMessageBox.warning(self, "Ошибка обновления", str(e))