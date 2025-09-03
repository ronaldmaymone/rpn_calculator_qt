from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout
import sys

class MyWidget(QWidget):
    def __init__(self):
        super(MyWidget, self).__init__()
        self.setGeometry(200, 200, 400, 100)
        self.setWindowTitle("Simple Calculator")
        self.label1 = QLabel("First Value = ")
        self.label2 = QLabel("Second Value = ")
        self.label3 = QLabel("Result = ")
        self.val1 = QLineEdit()
        self.val2 = QLineEdit()
        self.result = QLineEdit()
        self.plusBtn = QPushButton("+")
        self.minusBtn = QPushButton("-")
        self.multiplyBtn = QPushButton("*")
        self.divideBtn = QPushButton("/")
        self.vbox = QVBoxLayout
        self.hbox = QHBoxLayout()
        self.vbox.addWidget(self.label1)
        self.vbox.addWidget(self.val1)
        self.vbox.addWidget(self.label2)
        self.vbox.addWidget(self.val2)
        self.vbox.addWidget(self.label3)
        self.vbox.addWidget(self.result)