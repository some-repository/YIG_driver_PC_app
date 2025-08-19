# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QDoubleSpinBox, QLabel,
    QLineEdit, QPushButton, QRadioButton, QSizePolicy,
    QSpinBox, QTextEdit, QWidget)

class Ui_Widget(object):
    def setupUi(self, Widget):
        if not Widget.objectName():
            Widget.setObjectName(u"Widget")
        Widget.resize(461, 331)
        self.write_to_flash_button = QPushButton(Widget)
        self.write_to_flash_button.setObjectName(u"write_to_flash_button")
        self.write_to_flash_button.setGeometry(QRect(80, 100, 160, 25))
        self.enable_output_checkbox = QRadioButton(Widget)
        self.enable_output_checkbox.setObjectName(u"enable_output_checkbox")
        self.enable_output_checkbox.setGeometry(QRect(320, 100, 160, 25))
        self.current_1_spinbox = QDoubleSpinBox(Widget)
        self.current_1_spinbox.setObjectName(u"current_1_spinbox")
        self.current_1_spinbox.setGeometry(QRect(80, 30, 110, 25))
        self.current_1_spinbox.setCorrectionMode(QAbstractSpinBox.CorrectToNearestValue)
        self.current_1_spinbox.setDecimals(3)
        self.current_1_spinbox.setMaximum(500.000000000000000)
        self.current_1_spinbox.setSingleStep(0.007629000000000)
        self.current_1_spinbox.setStepType(QAbstractSpinBox.DefaultStepType)
        self.DAC_1_spinbox = QSpinBox(Widget)
        self.DAC_1_spinbox.setObjectName(u"DAC_1_spinbox")
        self.DAC_1_spinbox.setGeometry(QRect(190, 30, 90, 25))
        self.DAC_1_spinbox.setMaximum(65535)
        self.measured_current_label = QLabel(Widget)
        self.measured_current_label.setObjectName(u"measured_current_label")
        self.measured_current_label.setGeometry(QRect(320, 0, 130, 25))
        self.connect_button = QPushButton(Widget)
        self.connect_button.setObjectName(u"connect_button")
        self.connect_button.setGeometry(QRect(320, 180, 130, 25))
        self.channel_1_label = QLabel(Widget)
        self.channel_1_label.setObjectName(u"channel_1_label")
        self.channel_1_label.setGeometry(QRect(10, 30, 70, 25))
        self.channel_2_label = QLabel(Widget)
        self.channel_2_label.setObjectName(u"channel_2_label")
        self.channel_2_label.setGeometry(QRect(10, 60, 70, 25))
        self.current_2_spinbox = QDoubleSpinBox(Widget)
        self.current_2_spinbox.setObjectName(u"current_2_spinbox")
        self.current_2_spinbox.setGeometry(QRect(80, 60, 110, 25))
        self.current_2_spinbox.setDecimals(3)
        self.current_2_spinbox.setMaximum(500.000000000000000)
        self.DAC_2_spinbox = QSpinBox(Widget)
        self.DAC_2_spinbox.setObjectName(u"DAC_2_spinbox")
        self.DAC_2_spinbox.setGeometry(QRect(190, 60, 90, 25))
        self.DAC_2_spinbox.setMaximum(65535)
        self.text_output = QTextEdit(Widget)
        self.text_output.setObjectName(u"text_output")
        self.text_output.setGeometry(QRect(10, 210, 440, 110))
        self.text_output.setUndoRedoEnabled(True)
        self.text_output.setReadOnly(True)
        self.target_current_label = QLabel(Widget)
        self.target_current_label.setObjectName(u"target_current_label")
        self.target_current_label.setGeometry(QRect(80, 0, 100, 25))
        self.target_DAC_label = QLabel(Widget)
        self.target_DAC_label.setObjectName(u"target_DAC_label")
        self.target_DAC_label.setGeometry(QRect(190, 0, 120, 25))
        self.measured_current_1 = QLineEdit(Widget)
        self.measured_current_1.setObjectName(u"measured_current_1")
        self.measured_current_1.setGeometry(QRect(320, 30, 110, 25))
        self.measured_current_1.setReadOnly(True)
        self.measured_current_2 = QLineEdit(Widget)
        self.measured_current_2.setObjectName(u"measured_current_2")
        self.measured_current_2.setGeometry(QRect(320, 60, 110, 25))
        self.measured_current_2.setReadOnly(True)
        self.external_power_indicator = QLineEdit(Widget)
        self.external_power_indicator.setObjectName(u"external_power_indicator")
        self.external_power_indicator.setGeometry(QRect(80, 150, 280, 25))
        self.external_power_indicator.setFrame(False)
        self.external_power_indicator.setReadOnly(True)

        self.retranslateUi(Widget)

        QMetaObject.connectSlotsByName(Widget)
    # setupUi

    def retranslateUi(self, Widget):
        Widget.setWindowTitle(QCoreApplication.translate("Widget", u"YIG driver control app", None))
        self.write_to_flash_button.setText(QCoreApplication.translate("Widget", u"Write settings to flash", None))
        self.enable_output_checkbox.setText(QCoreApplication.translate("Widget", u"Enable output", None))
        self.current_1_spinbox.setSuffix(QCoreApplication.translate("Widget", u"mA", None))
        self.measured_current_label.setText(QCoreApplication.translate("Widget", u"Measured current", None))
        self.connect_button.setText(QCoreApplication.translate("Widget", u"Connect to device", None))
        self.channel_1_label.setText(QCoreApplication.translate("Widget", u"Channel 1", None))
        self.channel_2_label.setText(QCoreApplication.translate("Widget", u"Channel 2", None))
        self.current_2_spinbox.setSuffix(QCoreApplication.translate("Widget", u"mA", None))
        self.target_current_label.setText(QCoreApplication.translate("Widget", u"Target current", None))
        self.target_DAC_label.setText(QCoreApplication.translate("Widget", u"Target DAC value", None))
        self.measured_current_1.setText(QCoreApplication.translate("Widget", u"mA", None))
        self.measured_current_2.setText(QCoreApplication.translate("Widget", u"mA", None))
        self.external_power_indicator.setText(QCoreApplication.translate("Widget", u"External power supply availability ", None))
    # retranslateUi

