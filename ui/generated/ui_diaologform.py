# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DialogForm.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QGridLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 344)
        self.widget = QWidget(Dialog)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(0, 0, 401, 361))
        self.gridLayout = QGridLayout(self.widget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.LoginLabel = QLabel(self.widget)
        self.LoginLabel.setObjectName(u"LoginLabel")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(18)
        font.setBold(True)
        self.LoginLabel.setFont(font)

        self.gridLayout.addWidget(self.LoginLabel, 0, 0, 1, 1)

        self.LoginLineEdit = QLineEdit(self.widget)
        self.LoginLineEdit.setObjectName(u"LoginLineEdit")
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(20)
        self.LoginLineEdit.setFont(font1)

        self.gridLayout.addWidget(self.LoginLineEdit, 0, 1, 1, 2)

        self.PasswordLabel = QLabel(self.widget)
        self.PasswordLabel.setObjectName(u"PasswordLabel")
        self.PasswordLabel.setFont(font)

        self.gridLayout.addWidget(self.PasswordLabel, 1, 0, 1, 1)

        self.PasswordLineEdit = QLineEdit(self.widget)
        self.PasswordLineEdit.setObjectName(u"PasswordLineEdit")
        self.PasswordLineEdit.setFont(font1)
        self.PasswordLineEdit.setEchoMode(QLineEdit.Password)

        self.gridLayout.addWidget(self.PasswordLineEdit, 1, 1, 1, 2)

        self.RoleLabel = QLabel(self.widget)
        self.RoleLabel.setObjectName(u"RoleLabel")
        self.RoleLabel.setFont(font)

        self.gridLayout.addWidget(self.RoleLabel, 2, 0, 1, 1)

        self.comboBoxRole_3 = QComboBox(self.widget)
        self.comboBoxRole_3.addItem("")
        self.comboBoxRole_3.addItem("")
        self.comboBoxRole_3.setObjectName(u"comboBoxRole_3")

        self.gridLayout.addWidget(self.comboBoxRole_3, 2, 1, 1, 2)

        self.StatusLabel = QLabel(self.widget)
        self.StatusLabel.setObjectName(u"StatusLabel")
        self.StatusLabel.setFont(font)

        self.gridLayout.addWidget(self.StatusLabel, 3, 0, 1, 1)

        self.checkBoxBlocked = QComboBox(self.widget)
        self.checkBoxBlocked.addItem("")
        self.checkBoxBlocked.addItem("")
        self.checkBoxBlocked.setObjectName(u"checkBoxBlocked")

        self.gridLayout.addWidget(self.checkBoxBlocked, 3, 1, 1, 2)

        self.pushButtonSave = QPushButton(self.widget)
        self.pushButtonSave.setObjectName(u"pushButtonSave")
        font2 = QFont()
        font2.setFamilies([u"Times New Roman"])
        font2.setPointSize(16)
        self.pushButtonSave.setFont(font2)

        self.gridLayout.addWidget(self.pushButtonSave, 4, 0, 1, 2)

        self.pushButtonCancel = QPushButton(self.widget)
        self.pushButtonCancel.setObjectName(u"pushButtonCancel")
        self.pushButtonCancel.setFont(font2)

        self.gridLayout.addWidget(self.pushButtonCancel, 4, 2, 1, 1)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.LoginLabel.setText(QCoreApplication.translate("Dialog", u"\u041b\u043e\u0433\u0438\u043d", None))
        self.PasswordLabel.setText(QCoreApplication.translate("Dialog", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.RoleLabel.setText(QCoreApplication.translate("Dialog", u"\u0420\u043e\u043b\u044c", None))
        self.comboBoxRole_3.setItemText(0, QCoreApplication.translate("Dialog", u"Admin", None))
        self.comboBoxRole_3.setItemText(1, QCoreApplication.translate("Dialog", u"User", None))

        self.StatusLabel.setText(QCoreApplication.translate("Dialog", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435", None))
        self.checkBoxBlocked.setItemText(0, QCoreApplication.translate("Dialog", u"\u0417\u0430\u0431\u043b\u043e\u043a\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.checkBoxBlocked.setItemText(1, QCoreApplication.translate("Dialog", u"\u0420\u0430\u0437\u0431\u043b\u043e\u043a\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))

        self.pushButtonSave.setText(QCoreApplication.translate("Dialog", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.pushButtonCancel.setText(QCoreApplication.translate("Dialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication, QMainWindow

    app = QApplication(sys.argv)
    MainWindow = QMainWindow()
    ui = Ui_Dialog()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())