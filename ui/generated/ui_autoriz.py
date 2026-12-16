# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AutorizForm.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QFrame, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QWidget)

class Ui_AutorizForm(object):
    def setupUi(self, AutorizForm):
        if not AutorizForm.objectName():
            AutorizForm.setObjectName(u"AutorizForm")
        AutorizForm.resize(342, 383)

        self.widget = QWidget(AutorizForm)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(0, 0, 341, 380))
        self.formLayout = QFormLayout(self.widget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.LoginLabel = QLabel(self.widget)
        self.LoginLabel.setObjectName(u"LoginLabel")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(18)
        font.setBold(True)
        self.LoginLabel.setFont(font)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LoginLabel)

        self.LoginLineEdit = QLineEdit(self.widget)
        self.LoginLineEdit.setObjectName(u"LoginLineEdit")
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(20)
        self.LoginLineEdit.setFont(font1)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.LoginLineEdit)

        self.PasswordLabel = QLabel(self.widget)
        self.PasswordLabel.setObjectName(u"PasswordLabel")
        self.PasswordLabel.setFont(font)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.PasswordLabel)

        self.PasswordLineEdit = QLineEdit(self.widget)
        self.PasswordLineEdit.setObjectName(u"PasswordLineEdit")
        self.PasswordLineEdit.setFont(font1)
        self.PasswordLineEdit.setEchoMode(QLineEdit.Password)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.PasswordLineEdit)

        self.labelPuzzle = QLabel(self.widget)
        self.labelPuzzle.setObjectName(u"labelPuzzle")
        self.labelPuzzle.setMinimumSize(QSize(200, 200))
        self.labelPuzzle.setFrameShape(QFrame.Box)
        self.labelPuzzle.setAlignment(Qt.AlignCenter)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.SpanningRole, self.labelPuzzle)

        self.pushButton = QPushButton(self.widget)
        self.pushButton.setObjectName(u"pushButton")
        font2 = QFont()
        font2.setFamilies([u"Times New Roman"])
        font2.setPointSize(16)
        self.pushButton.setFont(font2)

        self.formLayout.setWidget(6, QFormLayout.ItemRole.SpanningRole, self.pushButton)

        self.pushButton_2 = QPushButton(self.widget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setFont(font2)

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.pushButton_2)


        self.retranslateUi(AutorizForm)

        QMetaObject.connectSlotsByName(AutorizForm)
    # setupUi

    def retranslateUi(self, AutorizForm):
        AutorizForm.setWindowTitle(QCoreApplication.translate("AutorizForm", u"Form", None))
        self.LoginLabel.setText(QCoreApplication.translate("AutorizForm", u"\u041b\u043e\u0433\u0438\u043d", None))
        self.PasswordLabel.setText(QCoreApplication.translate("AutorizForm", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.labelPuzzle.setText("")
        self.pushButton.setText(QCoreApplication.translate("AutorizForm", u"\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043a\u0430\u043f\u0447\u0443", None))
        self.pushButton_2.setText(QCoreApplication.translate("AutorizForm", u"\u0412\u043e\u0439\u0442\u0438", None))
    # retranslateUi

if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication, QMainWindow

    app = QApplication(sys.argv)
    MainWindow = QMainWindow()
    ui = Ui_AutorizForm()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())