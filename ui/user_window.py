from PySide6.QtWidgets import QMainWindow
from ui.generated.ui_userform import Ui_UserForm


class UserWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_UserForm()
        self.ui.setupUi(self)