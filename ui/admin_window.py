from PySide6.QtWidgets import QMainWindow
from ui.generated.ui_adminform import Ui_AdminPanel


class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AdminPanel()
        self.ui.setupUi(self)