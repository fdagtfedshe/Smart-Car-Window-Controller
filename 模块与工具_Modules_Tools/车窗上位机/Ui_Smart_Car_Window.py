# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Smart_Car_Window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QTabWidget,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(788, 711)
        icon = QIcon()
        iconThemeName = u"address-book-new"
        if QIcon.hasThemeIcon(iconThemeName):
            icon = QIcon.fromTheme(iconThemeName)
        else:
            icon.addFile(u"4e6231280a461ec73775ab2d33c416fb9982d3abfdbb-MH2Pl4_fw658.webp", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        Form.setWindowIcon(icon)
        Form.setAutoFillBackground(False)
        self.tabWidget = QTabWidget(Form)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(30, 0, 754, 691))
        self.tabWidget.setAutoFillBackground(True)
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_3 = QVBoxLayout(self.tab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.textEdit_Recive = QTextEdit(self.tab)
        self.textEdit_Recive.setObjectName(u"textEdit_Recive")

        self.horizontalLayout_10.addWidget(self.textEdit_Recive)

        self.groupBox = QGroupBox(self.tab)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.comboBox_com = QComboBox(self.groupBox)
        self.comboBox_com.setObjectName(u"comboBox_com")

        self.gridLayout.addWidget(self.comboBox_com, 0, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.comboBox_Baud = QComboBox(self.groupBox)
        self.comboBox_Baud.setObjectName(u"comboBox_Baud")

        self.horizontalLayout.addWidget(self.comboBox_Baud)


        self.gridLayout.addLayout(self.horizontalLayout, 1, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.comboBox_Stop = QComboBox(self.groupBox)
        self.comboBox_Stop.setObjectName(u"comboBox_Stop")

        self.horizontalLayout_2.addWidget(self.comboBox_Stop)


        self.gridLayout.addLayout(self.horizontalLayout_2, 2, 0, 1, 1)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_3.addWidget(self.label_3)

        self.comboBox_Data = QComboBox(self.groupBox)
        self.comboBox_Data.setObjectName(u"comboBox_Data")

        self.horizontalLayout_3.addWidget(self.comboBox_Data)


        self.gridLayout.addLayout(self.horizontalLayout_3, 3, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_4.addWidget(self.label_4)

        self.comboBox_Check = QComboBox(self.groupBox)
        self.comboBox_Check.setObjectName(u"comboBox_Check")

        self.horizontalLayout_4.addWidget(self.comboBox_Check)


        self.gridLayout.addLayout(self.horizontalLayout_4, 4, 0, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.pushButton_Open = QPushButton(self.groupBox)
        self.pushButton_Open.setObjectName(u"pushButton_Open")

        self.horizontalLayout_5.addWidget(self.pushButton_Open)


        self.gridLayout.addLayout(self.horizontalLayout_5, 5, 0, 1, 1)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.pushButton_2 = QPushButton(self.groupBox)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setEnabled(False)

        self.horizontalLayout_6.addWidget(self.pushButton_2)

        self.pushButton_Clear = QPushButton(self.groupBox)
        self.pushButton_Clear.setObjectName(u"pushButton_Clear")

        self.horizontalLayout_6.addWidget(self.pushButton_Clear)


        self.gridLayout.addLayout(self.horizontalLayout_6, 6, 0, 1, 1)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.checkBox_HEX = QCheckBox(self.groupBox)
        self.checkBox_HEX.setObjectName(u"checkBox_HEX")

        self.horizontalLayout_7.addWidget(self.checkBox_HEX)

        self.checkBox_DTR = QCheckBox(self.groupBox)
        self.checkBox_DTR.setObjectName(u"checkBox_DTR")

        self.horizontalLayout_7.addWidget(self.checkBox_DTR)


        self.gridLayout.addLayout(self.horizontalLayout_7, 7, 0, 1, 1)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.checkBox_RTS = QCheckBox(self.groupBox)
        self.checkBox_RTS.setObjectName(u"checkBox_RTS")

        self.horizontalLayout_8.addWidget(self.checkBox_RTS)

        self.checkBox_4 = QCheckBox(self.groupBox)
        self.checkBox_4.setObjectName(u"checkBox_4")
        self.checkBox_4.setEnabled(False)

        self.horizontalLayout_8.addWidget(self.checkBox_4)


        self.gridLayout.addLayout(self.horizontalLayout_8, 8, 0, 1, 1)

        self.checkBox_Time = QCheckBox(self.groupBox)
        self.checkBox_Time.setObjectName(u"checkBox_Time")

        self.gridLayout.addWidget(self.checkBox_Time, 9, 0, 1, 1)


        self.horizontalLayout_10.addWidget(self.groupBox)


        self.verticalLayout_3.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.textEdit_Send = QTextEdit(self.tab)
        self.textEdit_Send.setObjectName(u"textEdit_Send")

        self.horizontalLayout_9.addWidget(self.textEdit_Send)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.pushButton_Send = QPushButton(self.tab)
        self.pushButton_Send.setObjectName(u"pushButton_Send")

        self.verticalLayout.addWidget(self.pushButton_Send)

        self.pushButton_SendClear = QPushButton(self.tab)
        self.pushButton_SendClear.setObjectName(u"pushButton_SendClear")

        self.verticalLayout.addWidget(self.pushButton_SendClear)


        self.horizontalLayout_9.addLayout(self.verticalLayout)


        self.horizontalLayout_13.addLayout(self.horizontalLayout_9)


        self.verticalLayout_3.addLayout(self.horizontalLayout_13)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.checkBox_TimeSend = QCheckBox(self.tab)
        self.checkBox_TimeSend.setObjectName(u"checkBox_TimeSend")

        self.horizontalLayout_11.addWidget(self.checkBox_TimeSend)

        self.label_6 = QLabel(self.tab)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_11.addWidget(self.label_6)

        self.lineEdit_IntervalTime = QLineEdit(self.tab)
        self.lineEdit_IntervalTime.setObjectName(u"lineEdit_IntervalTime")

        self.horizontalLayout_11.addWidget(self.lineEdit_IntervalTime)

        self.label_7 = QLabel(self.tab)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_11.addWidget(self.label_7)

        self.horizontalSpacer = QSpacerItem(448, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.checkBox_HEXSend = QCheckBox(self.tab)
        self.checkBox_HEXSend.setObjectName(u"checkBox_HEXSend")

        self.horizontalLayout_12.addWidget(self.checkBox_HEXSend)

        self.checkBox_End = QCheckBox(self.tab)
        self.checkBox_End.setObjectName(u"checkBox_End")

        self.horizontalLayout_12.addWidget(self.checkBox_End)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_2)


        self.verticalLayout_2.addLayout(self.horizontalLayout_12)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)

        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.groupBox_2 = QGroupBox(self.tab_2)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setGeometry(QRect(10, 0, 491, 381))
        self.gridLayout_2 = QGridLayout(self.groupBox_2)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_window1_img = QLabel(self.groupBox_2)
        self.label_window1_img.setObjectName(u"label_window1_img")

        self.horizontalLayout_25.addWidget(self.label_window1_img)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.label_25 = QLabel(self.groupBox_2)
        self.label_25.setObjectName(u"label_25")

        self.horizontalLayout_23.addWidget(self.label_25)

        self.label_window1_ir = QLabel(self.groupBox_2)
        self.label_window1_ir.setObjectName(u"label_window1_ir")

        self.horizontalLayout_23.addWidget(self.label_window1_ir)


        self.verticalLayout_8.addLayout(self.horizontalLayout_23)

        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.label_12 = QLabel(self.groupBox_2)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_33.addWidget(self.label_12)

        self.label_window1_percent = QLabel(self.groupBox_2)
        self.label_window1_percent.setObjectName(u"label_window1_percent")
        self.label_window1_percent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_33.addWidget(self.label_window1_percent)


        self.verticalLayout_8.addLayout(self.horizontalLayout_33)


        self.horizontalLayout_25.addLayout(self.verticalLayout_8)


        self.gridLayout_2.addLayout(self.horizontalLayout_25, 0, 0, 1, 2)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_window2_img = QLabel(self.groupBox_2)
        self.label_window2_img.setObjectName(u"label_window2_img")

        self.horizontalLayout_24.addWidget(self.label_window2_img)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.label_17 = QLabel(self.groupBox_2)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_21.addWidget(self.label_17)

        self.label_window2_ir_2 = QLabel(self.groupBox_2)
        self.label_window2_ir_2.setObjectName(u"label_window2_ir_2")

        self.horizontalLayout_21.addWidget(self.label_window2_ir_2)


        self.verticalLayout_7.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_10 = QLabel(self.groupBox_2)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_22.addWidget(self.label_10)

        self.label_window2_percent = QLabel(self.groupBox_2)
        self.label_window2_percent.setObjectName(u"label_window2_percent")
        self.label_window2_percent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_22.addWidget(self.label_window2_percent)


        self.verticalLayout_7.addLayout(self.horizontalLayout_22)


        self.horizontalLayout_24.addLayout(self.verticalLayout_7)


        self.gridLayout_2.addLayout(self.horizontalLayout_24, 0, 2, 1, 2)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_window3_img = QLabel(self.groupBox_2)
        self.label_window3_img.setObjectName(u"label_window3_img")

        self.horizontalLayout_16.addWidget(self.label_window3_img)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.label_26 = QLabel(self.groupBox_2)
        self.label_26.setObjectName(u"label_26")

        self.horizontalLayout_35.addWidget(self.label_26)

        self.label_window3_ir = QLabel(self.groupBox_2)
        self.label_window3_ir.setObjectName(u"label_window3_ir")

        self.horizontalLayout_35.addWidget(self.label_window3_ir)


        self.verticalLayout_5.addLayout(self.horizontalLayout_35)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_13 = QLabel(self.groupBox_2)
        self.label_13.setObjectName(u"label_13")

        self.verticalLayout_4.addWidget(self.label_13)

        self.label_8 = QLabel(self.groupBox_2)
        self.label_8.setObjectName(u"label_8")

        self.verticalLayout_4.addWidget(self.label_8)


        self.horizontalLayout_15.addLayout(self.verticalLayout_4)

        self.label_window3_percent = QLabel(self.groupBox_2)
        self.label_window3_percent.setObjectName(u"label_window3_percent")
        self.label_window3_percent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_15.addWidget(self.label_window3_percent)


        self.verticalLayout_5.addLayout(self.horizontalLayout_15)


        self.horizontalLayout_16.addLayout(self.verticalLayout_5)


        self.gridLayout_2.addLayout(self.horizontalLayout_16, 1, 0, 1, 2)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_window4_img = QLabel(self.groupBox_2)
        self.label_window4_img.setObjectName(u"label_window4_img")

        self.horizontalLayout_18.addWidget(self.label_window4_img)

        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.label_27 = QLabel(self.groupBox_2)
        self.label_27.setObjectName(u"label_27")

        self.horizontalLayout_38.addWidget(self.label_27)

        self.label_window4_ir = QLabel(self.groupBox_2)
        self.label_window4_ir.setObjectName(u"label_window4_ir")

        self.horizontalLayout_38.addWidget(self.label_window4_ir)


        self.verticalLayout_11.addLayout(self.horizontalLayout_38)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_14 = QLabel(self.groupBox_2)
        self.label_14.setObjectName(u"label_14")

        self.verticalLayout_6.addWidget(self.label_14)

        self.label_9 = QLabel(self.groupBox_2)
        self.label_9.setObjectName(u"label_9")

        self.verticalLayout_6.addWidget(self.label_9)


        self.horizontalLayout_17.addLayout(self.verticalLayout_6)

        self.label_window4_percent = QLabel(self.groupBox_2)
        self.label_window4_percent.setObjectName(u"label_window4_percent")
        self.label_window4_percent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_17.addWidget(self.label_window4_percent)


        self.verticalLayout_11.addLayout(self.horizontalLayout_17)


        self.horizontalLayout_18.addLayout(self.verticalLayout_11)


        self.gridLayout_2.addLayout(self.horizontalLayout_18, 1, 2, 1, 2)

        self.horizontalSpacer_3 = QSpacerItem(168, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 2, 0, 1, 1)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_16 = QLabel(self.groupBox_2)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_14.addWidget(self.label_16)

        self.label_windows_rain = QLabel(self.groupBox_2)
        self.label_windows_rain.setObjectName(u"label_windows_rain")

        self.horizontalLayout_14.addWidget(self.label_windows_rain)


        self.gridLayout_2.addLayout(self.horizontalLayout_14, 2, 1, 1, 2)

        self.horizontalSpacer_4 = QSpacerItem(167, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_4, 2, 3, 1, 1)

        self.groupBox_Warning = QGroupBox(self.tab_2)
        self.groupBox_Warning.setObjectName(u"groupBox_Warning")
        self.groupBox_Warning.setGeometry(QRect(510, 10, 231, 291))
        self.verticalLayout_9 = QVBoxLayout(self.groupBox_Warning)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.textEdit_Warning = QTextEdit(self.groupBox_Warning)
        self.textEdit_Warning.setObjectName(u"textEdit_Warning")

        self.verticalLayout_9.addWidget(self.textEdit_Warning)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.pushButton_ClearWarning = QPushButton(self.groupBox_Warning)
        self.pushButton_ClearWarning.setObjectName(u"pushButton_ClearWarning")

        self.horizontalLayout_26.addWidget(self.pushButton_ClearWarning)

        self.checkBox_ShowWarningTime = QCheckBox(self.groupBox_Warning)
        self.checkBox_ShowWarningTime.setObjectName(u"checkBox_ShowWarningTime")

        self.horizontalLayout_26.addWidget(self.checkBox_ShowWarningTime)


        self.verticalLayout_9.addLayout(self.horizontalLayout_26)

        self.groupBox_4 = QGroupBox(self.tab_2)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.groupBox_4.setGeometry(QRect(510, 310, 231, 111))
        self.label_11 = QLabel(self.groupBox_4)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(11, 26, 84, 16))
        self.label_18 = QLabel(self.groupBox_4)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setGeometry(QRect(11, 51, 84, 16))
        self.label_contorl_mode = QLabel(self.groupBox_4)
        self.label_contorl_mode.setObjectName(u"label_contorl_mode")
        self.label_contorl_mode.setGeometry(QRect(119, 26, 48, 16))
        self.label_motor_mode = QLabel(self.groupBox_4)
        self.label_motor_mode.setObjectName(u"label_motor_mode")
        self.label_motor_mode.setGeometry(QRect(119, 51, 84, 16))
        self.label_24 = QLabel(self.groupBox_4)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setGeometry(QRect(10, 80, 91, 16))
        self.label_motor_mode_2 = QLabel(self.groupBox_4)
        self.label_motor_mode_2.setObjectName(u"label_motor_mode_2")
        self.label_motor_mode_2.setGeometry(QRect(160, 110, 84, 16))
        self.label_motor_current_motor = QLabel(self.groupBox_4)
        self.label_motor_current_motor.setObjectName(u"label_motor_current_motor")
        self.label_motor_current_motor.setGeometry(QRect(120, 80, 84, 16))
        self.groupBox_3 = QGroupBox(self.tab_2)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setGeometry(QRect(10, 380, 491, 281))
        self.textEdit_WindowData = QTextEdit(self.groupBox_3)
        self.textEdit_WindowData.setObjectName(u"textEdit_WindowData")
        self.textEdit_WindowData.setGeometry(QRect(10, 20, 471, 251))
        self.groupBox_5 = QGroupBox(self.tab_2)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.groupBox_5.setGeometry(QRect(510, 420, 231, 241))
        self.verticalLayout_10 = QVBoxLayout(self.groupBox_5)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.comboBox_Window_Com = QComboBox(self.groupBox_5)
        self.comboBox_Window_Com.setObjectName(u"comboBox_Window_Com")

        self.verticalLayout_10.addWidget(self.comboBox_Window_Com)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.label_19 = QLabel(self.groupBox_5)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_27.addWidget(self.label_19)

        self.comboBox_WindowBaud = QComboBox(self.groupBox_5)
        self.comboBox_WindowBaud.setObjectName(u"comboBox_WindowBaud")

        self.horizontalLayout_27.addWidget(self.comboBox_WindowBaud)


        self.verticalLayout_10.addLayout(self.horizontalLayout_27)

        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_20 = QLabel(self.groupBox_5)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_28.addWidget(self.label_20)

        self.comboBox_WindowStop = QComboBox(self.groupBox_5)
        self.comboBox_WindowStop.setObjectName(u"comboBox_WindowStop")

        self.horizontalLayout_28.addWidget(self.comboBox_WindowStop)


        self.verticalLayout_10.addLayout(self.horizontalLayout_28)

        self.horizontalLayout_29 = QHBoxLayout()
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.label_21 = QLabel(self.groupBox_5)
        self.label_21.setObjectName(u"label_21")

        self.horizontalLayout_29.addWidget(self.label_21)

        self.comboBox_WindowData = QComboBox(self.groupBox_5)
        self.comboBox_WindowData.setObjectName(u"comboBox_WindowData")

        self.horizontalLayout_29.addWidget(self.comboBox_WindowData)


        self.verticalLayout_10.addLayout(self.horizontalLayout_29)

        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.label_22 = QLabel(self.groupBox_5)
        self.label_22.setObjectName(u"label_22")

        self.horizontalLayout_30.addWidget(self.label_22)

        self.comboBox_WindowCheck = QComboBox(self.groupBox_5)
        self.comboBox_WindowCheck.setObjectName(u"comboBox_WindowCheck")

        self.horizontalLayout_30.addWidget(self.comboBox_WindowCheck)


        self.verticalLayout_10.addLayout(self.horizontalLayout_30)

        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_23 = QLabel(self.groupBox_5)
        self.label_23.setObjectName(u"label_23")

        self.horizontalLayout_31.addWidget(self.label_23)

        self.pushButton_WindowOpen = QPushButton(self.groupBox_5)
        self.pushButton_WindowOpen.setObjectName(u"pushButton_WindowOpen")

        self.horizontalLayout_31.addWidget(self.pushButton_WindowOpen)


        self.verticalLayout_10.addLayout(self.horizontalLayout_31)

        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.checkBox_Time_2 = QCheckBox(self.groupBox_5)
        self.checkBox_Time_2.setObjectName(u"checkBox_Time_2")

        self.horizontalLayout_32.addWidget(self.checkBox_Time_2)

        self.pushButton_WindowDataClear = QPushButton(self.groupBox_5)
        self.pushButton_WindowDataClear.setObjectName(u"pushButton_WindowDataClear")

        self.horizontalLayout_32.addWidget(self.pushButton_WindowDataClear)


        self.verticalLayout_10.addLayout(self.horizontalLayout_32)

        self.tabWidget.addTab(self.tab_2, "")

        self.retranslateUi(Form)

        self.tabWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u4e32\u53e3\u9009\u62e9", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u6ce2\u7279\u7387\uff1a", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u505c\u6b62\u4f4d;", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u6570\u636e\u4f4d;", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u6821\u9a8c\u4f4d;", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u4e32\u53e3\u64cd\u4f5c\uff1a", None))
        self.pushButton_Open.setText(QCoreApplication.translate("Form", u"\u6253\u5f00\u4e32\u53e3", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"\u4fdd\u5b58\u4e32\u53e3", None))
        self.pushButton_Clear.setText(QCoreApplication.translate("Form", u"\u6e05\u9664\u63a5\u6536", None))
        self.checkBox_HEX.setText(QCoreApplication.translate("Form", u"16\u8fdb\u5236\u663e\u793a", None))
        self.checkBox_DTR.setText(QCoreApplication.translate("Form", u"DTR", None))
        self.checkBox_RTS.setText(QCoreApplication.translate("Form", u"RTS", None))
        self.checkBox_4.setText(QCoreApplication.translate("Form", u"\u81ea\u52a8\u4fdd\u5b58", None))
        self.checkBox_Time.setText(QCoreApplication.translate("Form", u"\u663e\u793a\u65f6\u95f4\u6233", None))
        self.pushButton_Send.setText(QCoreApplication.translate("Form", u"\u53d1\u9001", None))
        self.pushButton_SendClear.setText(QCoreApplication.translate("Form", u"\u6e05\u9664\u53d1\u9001", None))
        self.checkBox_TimeSend.setText(QCoreApplication.translate("Form", u"\u5b9a\u65f6\u53d1\u9001", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"\u5468\u671f", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"ms", None))
        self.checkBox_HEXSend.setText(QCoreApplication.translate("Form", u"16\u8fdb\u5236\u53d1\u9001", None))
        self.checkBox_End.setText(QCoreApplication.translate("Form", u"\u53d1\u9001\u65b0\u884c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("Form", u"\u4e32\u53e3\u52a9\u624b", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u8f66\u7a97\u72b6\u6001", None))
        self.label_window1_img.setText(QCoreApplication.translate("Form", u"label_window1_img", None))
        self.label_25.setText(QCoreApplication.translate("Form", u"\u7ea2\u5916\u9632\u5939\u62a5\u8b66\uff1a", None))
        self.label_window1_ir.setText(QCoreApplication.translate("Form", u"\u6b63\u5e38", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"\u4e3b\u9a7e\u8f66\u7a97\u5f00\u5408\u5ea6\uff1a", None))
        self.label_window1_percent.setText(QCoreApplication.translate("Form", u"0%", None))
        self.label_window2_img.setText(QCoreApplication.translate("Form", u"label_window2_img", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"\u7ea2\u5916\u9632\u5939\u62a5\u8b66\uff1a", None))
        self.label_window2_ir_2.setText(QCoreApplication.translate("Form", u"\u6b63\u5e38", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"\u526f\u9a7e\u8f66\u7a97\u5f00\u5408\u5ea6\uff1a", None))
        self.label_window2_percent.setText(QCoreApplication.translate("Form", u"0%", None))
        self.label_window3_img.setText(QCoreApplication.translate("Form", u"label_window3_img", None))
        self.label_26.setText(QCoreApplication.translate("Form", u"\u7ea2\u5916\u9632\u5939\u62a5\u8b66\uff1a", None))
        self.label_window3_ir.setText(QCoreApplication.translate("Form", u"\u6b63\u5e38", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"\u540e\u6392\u5de6\u4fa7\u8f66\u7a97", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"    \u5f00\u5408\u5ea6\uff1a", None))
        self.label_window3_percent.setText(QCoreApplication.translate("Form", u"0%", None))
        self.label_window4_img.setText(QCoreApplication.translate("Form", u"label_window4_img", None))
        self.label_27.setText(QCoreApplication.translate("Form", u"\u7ea2\u5916\u9632\u5939\u62a5\u8b66\uff1a", None))
        self.label_window4_ir.setText(QCoreApplication.translate("Form", u"\u6b63\u5e38", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"\u540e\u6392\u53f3\u4fa7\u8f66\u7a97", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"    \u5f00\u5408\u5ea6\uff1a", None))
        self.label_window4_percent.setText(QCoreApplication.translate("Form", u"0%", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"\u8f66\u5916\u96e8\u6c34\u62a5\u8b66\uff1a", None))
        self.label_windows_rain.setText(QCoreApplication.translate("Form", u"\u6b63\u5e38", None))
        self.groupBox_Warning.setTitle(QCoreApplication.translate("Form", u"\u62a5\u8b66\u4fe1\u606f\u533a", None))
        self.pushButton_ClearWarning.setText(QCoreApplication.translate("Form", u"\u6e05\u9664\u62a5\u8b66\u65e5\u5fd7", None))
        self.checkBox_ShowWarningTime.setText(QCoreApplication.translate("Form", u"\u663e\u793a\u65f6\u95f4\u6233", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("Form", u"\u6a21\u5f0f\u663e\u793a\u533a", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"\u5f53\u524d\u63a7\u5236\u6a21\u5f0f\uff1a", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"\u5f53\u524d\u7535\u673a\u6a21\u5f0f\uff1a", None))
        self.label_contorl_mode.setText(QCoreApplication.translate("Form", u"\u624b\u52a8\u6a21\u5f0f", None))
        self.label_motor_mode.setText(QCoreApplication.translate("Form", u"\u5355\u7535\u673a\u63a7\u5236\u6a21\u5f0f", None))
        self.label_24.setText(QCoreApplication.translate("Form", u"\u5f53\u524d\u9009\u4e2d\u7684\u7535\u673a\uff1a", None))
        self.label_motor_mode_2.setText(QCoreApplication.translate("Form", u"\u5355\u7535\u673a\u63a7\u5236\u6a21\u5f0f", None))
        self.label_motor_current_motor.setText(QCoreApplication.translate("Form", u"\u7535\u673a1", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Form", u"\u62a5\u6587\u4fe1\u606f\u663e\u793a", None))
        self.groupBox_5.setTitle(QCoreApplication.translate("Form", u"\u4e32\u53e3\u9009\u62e9", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"\u6ce2\u7279\u7387\uff1a", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"\u505c\u6b62\u4f4d:", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"\u6570\u636e\u4f4d:", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"\u6821\u9a8c\u4f4d:", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"\u4e32\u53e3\u64cd\u4f5c\uff1a", None))
        self.pushButton_WindowOpen.setText(QCoreApplication.translate("Form", u"\u5f00\u59cb\u76d1\u63a7", None))
        self.checkBox_Time_2.setText(QCoreApplication.translate("Form", u"\u663e\u793a\u65f6\u95f4\u6233", None))
        self.pushButton_WindowDataClear.setText(QCoreApplication.translate("Form", u"\u6e05\u9664\u63a5\u6536", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("Form", u"\u8f66\u7a97\u76d1\u63a7", None))
    # retranslateUi

