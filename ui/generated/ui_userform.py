# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'UserForm.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QPushButton, QSizePolicy,
    QWidget)

class Ui_UserForm(object):
    def setupUi(self, UserForm):
        if not UserForm.objectName():
            UserForm.setObjectName(u"UserForm")
        UserForm.resize(540, 311)
        self.label = QLabel(UserForm)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(140, 0, 281, 121))
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(16)
        self.label.setFont(font)
        self.pushButtonLogout = QPushButton(UserForm)
        self.pushButtonLogout.setObjectName(u"pushButtonLogout")
        self.pushButtonLogout.setGeometry(QRect(390, 230, 141, 61))
        self.pushButtonLogout.setFont(font)

        self.retranslateUi(UserForm)

        QMetaObject.connectSlotsByName(UserForm)
    # setupUi

    def retranslateUi(self, UserForm):
        UserForm.setWindowTitle(QCoreApplication.translate("UserForm", u"Form", None))
        self.label.setText(QCoreApplication.translate("UserForm", u"<html><head/><body><p>\u0414\u043e\u0431\u0440\u043e \u043f\u043e\u0436\u0430\u043b\u043e\u0432\u0430\u0442\u044c, [\u041b\u043e\u0433\u0438\u043d]!</p><p> \u0412\u044b \u0432\u043e\u0448\u043b\u0438 \u043a\u0430\u043a \u041f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044c</p></body></html>", None))
        self.pushButtonLogout.setText(QCoreApplication.translate("UserForm", u"\u0412\u044b\u0439\u0442\u0438", None))
    # retranslateUi

