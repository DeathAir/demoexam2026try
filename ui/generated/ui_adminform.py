# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AdminPanelForm.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_AdminPanel(object):
    def setupUi(self, AdminPanel):
        if not AdminPanel.objectName():
            AdminPanel.setObjectName(u"AdminPanel")
        AdminPanel.resize(491, 585)
        self.layoutWidget = QWidget(AdminPanel)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(0, 0, 491, 581))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.tableWidget = QTableWidget(self.layoutWidget)
        if (self.tableWidget.columnCount() < 5):
            self.tableWidget.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableWidget.setObjectName(u"tableWidget")

        self.verticalLayout.addWidget(self.tableWidget)

        self.pushButtonAddUser = QPushButton(self.layoutWidget)
        self.pushButtonAddUser.setObjectName(u"pushButtonAddUser")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(12)
        self.pushButtonAddUser.setFont(font)

        self.verticalLayout.addWidget(self.pushButtonAddUser)

        self.pushButtonEditUser = QPushButton(self.layoutWidget)
        self.pushButtonEditUser.setObjectName(u"pushButtonEditUser")
        self.pushButtonEditUser.setFont(font)

        self.verticalLayout.addWidget(self.pushButtonEditUser)

        self.pushButtonRefresh = QPushButton(self.layoutWidget)
        self.pushButtonRefresh.setObjectName(u"pushButtonRefresh")
        self.pushButtonRefresh.setFont(font)

        self.verticalLayout.addWidget(self.pushButtonRefresh)


        self.retranslateUi(AdminPanel)

        QMetaObject.connectSlotsByName(AdminPanel)
    # setupUi

    def retranslateUi(self, AdminPanel):
        AdminPanel.setWindowTitle(QCoreApplication.translate("AdminPanel", u"Form", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("AdminPanel", u"id", None))
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("AdminPanel", u"login", None))
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("AdminPanel", u"password", None))
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("AdminPanel", u"role", None))
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("AdminPanel", u"is_active", None))
        self.pushButtonAddUser.setText(QCoreApplication.translate("AdminPanel", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.pushButtonEditUser.setText(QCoreApplication.translate("AdminPanel", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c / \u0420\u0430\u0437\u0431\u043b\u043e\u043a\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.pushButtonRefresh.setText(QCoreApplication.translate("AdminPanel", u"\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0441\u043f\u0438\u0441\u043e\u043a", None))
    # retranslateUi

