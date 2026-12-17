import psycopg
from PySide6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QMessageBox,
    QDialog, QFormLayout, QLineEdit, QCheckBox,
    QDialogButtonBox, QAbstractItemView, QPushButton
)
from ui.generated.ui_adminform import Ui_AdminPanel


class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AdminPanel()
        self.ui.setupUi(self)

        # Настройка таблицы: выбор строки, без прямого редактирования ячеек
        self.ui.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)

        self.ui.tableWidget.setColumnCount(5)
        self.ui.tableWidget.setHorizontalHeaderLabels(
            ["id", "login", "password", "role", "status"]
        )

        # Кнопка "Выйти" (добавляем программно в layout)
        self.pushButtonLogout = QPushButton("Выйти", self)
        self.pushButtonLogout.setObjectName("pushButtonLogout")
        self.ui.verticalLayout.addWidget(self.pushButtonLogout)

        self.db = None
        self.connect_db()

        self.ui.pushButtonRefresh.clicked.connect(self.load_users)
        self.ui.pushButtonAddUser.clicked.connect(self.add_user)
        self.ui.pushButtonEditUser.clicked.connect(self.edit_user)
        self.pushButtonLogout.clicked.connect(self.logout)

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

        dlg = QDialog(self)
        dlg.setWindowTitle("Добавить пользователя")
        form = QFormLayout(dlg)

        login_edit = QLineEdit()
        pass_edit = QLineEdit()
        role_edit = QLineEdit("user")
        active_cb = QCheckBox("Активен")
        active_cb.setChecked(True)

        form.addRow("Логин:", login_edit)
        form.addRow("Пароль:", pass_edit)
        form.addRow("Роль:", role_edit)
        form.addRow(active_cb)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(dlg.accept)
        buttons.rejected.connect(dlg.reject)
        form.addRow(buttons)

        if dlg.exec() != QDialog.Accepted:
            return

        login = login_edit.text().strip()
        password = pass_edit.text().strip()
        role = role_edit.text().strip() or "user"

        if not login or not password:
            QMessageBox.warning(self, "Ошибка ввода", "Логин и пароль обязательны.")
            return

        try:
            with self.db.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO users
                        (login, password, role, is_active, failed_attempts, created_at, updated_at)
                    VALUES
                        (%s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                    """,
                    (login, password, role, active_cb.isChecked(), 0)
                )
            self.db.commit()
            self.load_users()
        except Exception as e:
            self.db.rollback()
            QMessageBox.warning(self, "Ошибка добавления", str(e))

    def edit_user(self):
        if not self.db:
            return

        selected_row = self.ui.tableWidget.currentRow()
        if selected_row < 0:
            QMessageBox.information(self, "Внимание", "Выберите пользователя в таблице.")
            return

        user_id = int(self.ui.tableWidget.item(selected_row, 0).text())
        old_login = self.ui.tableWidget.item(selected_row, 1).text()
        old_password = self.ui.tableWidget.item(selected_row, 2).text()
        old_role = self.ui.tableWidget.item(selected_row, 3).text()
        old_active = self.ui.tableWidget.item(selected_row, 4).text().strip().lower() == "true"

        dlg = QDialog(self)
        dlg.setWindowTitle(f"Редактировать пользователя (ID {user_id})")
        form = QFormLayout(dlg)

        login_edit = QLineEdit(old_login)
        pass_edit = QLineEdit(old_password)
        role_edit = QLineEdit(old_role)
        active_cb = QCheckBox("Активен (разблокирован)")
        active_cb.setChecked(old_active)

        form.addRow("Логин:", login_edit)
        form.addRow("Пароль:", pass_edit)
        form.addRow("Роль:", role_edit)
        form.addRow(active_cb)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(dlg.accept)
        buttons.rejected.connect(dlg.reject)
        form.addRow(buttons)

        if dlg.exec() != QDialog.Accepted:
            return

        new_login = login_edit.text().strip()
        new_password = pass_edit.text().strip()
        new_role = role_edit.text().strip() or "user"
        new_active = active_cb.isChecked()

        if not new_login or not new_password:
            QMessageBox.warning(self, "Ошибка ввода", "Логин и пароль обязательны.")
            return

        try:
            with self.db.cursor() as cur:
                cur.execute(
                    """
                    UPDATE users
                    SET login = %s,
                        password = %s,
                        role = %s,
                        is_active = %s,
                        failed_attempts = 0,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE id = %s
                    """,
                    (new_login, new_password, new_role, new_active, user_id)
                )
            self.db.commit()
            self.load_users()
        except Exception as e:
            self.db.rollback()
            QMessageBox.warning(self, "Ошибка обновления", str(e))

    def logout(self):
        # Закрываем соединение с БД и возвращаемся на окно авторизации
        if self.db:
            self.db.close()
        from ui.auth_window import AuthWindow
        self.auth_window = AuthWindow()
        self.auth_window.show()
        self.close()