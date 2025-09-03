from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QLineEdit, QPushButton


class MyWidget(QWidget):
    def __init__(self):
        super(MyWidget,self).__init__()
        self.setGeometry(100,100,200,50)
        self.setWindowTitle("Calculator")
        self.r1 = QLabel("a = ")
        self.r2 = QLabel("b = ")
        self.r3 = QLabel("a + b = ")
        self.t1 = QLineEdit()
        self.t2 = QLineEdit()
        self.t3 = QLineEdit()
        self.b1 = QPushButton("Calculate")
        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.r1)
        self.vbox.addWidget(self.t1)
        self.vbox.addWidget(self.r2)
        self.vbox.addWidget(self.t2)
        self.vbox.addWidget(self.b1)
        self.vbox.addWidget(self.r3)
        self.vbox.addWidget(self.t3)
        self.setLayout(self.vbox)

        self.b1.clicked.connect(self.onClickB1)
    

    def onClickB1(self):
        valA = float(self.t1.text())
        valB = float(self.t2.text())
        self.t3.setText(str(valA+valB))
        print("Button Clicked!")
    
    def button(self,text,function):
        pass