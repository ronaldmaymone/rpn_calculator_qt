# from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QLineEdit, QPushButton, QHBoxLayout
# from calculator import RPNCalculator


# class MyWidget(QWidget):
#     def __init__(self, calculator : RPNCalculator):
#         super(MyWidget,self).__init__()
#         self.setGeometry(100,100,200,50)
#         self.setWindowTitle("RPN Calculator")
#         self.calculator = calculator

#         self.createButtonsLayout()


#     def button(self,text,onClick:callable):
#         button = QPushButton(text)
#         button.clicked.connect(onClick)
#         return button
    
#     def onClickNumber(self,number):
#         self.calculator.stack.push(number)

#     def onClickOperator(self,operator):
#         if operator == "+":
#             self.calculator.add()
#         elif operator == "-":
#             self.calculator.subtract()
#         elif operator == "*":
#             self.calculator.multiply()
#         elif operator == "/":
#             self.calculator.divide()
#         elif operator == "=":
#             pass
#         self.updateDisplay()

#     def updateDisplay(self):
#         stack_data = self.calculator.dump_stack()
#         stack_text = "-".join(map(str, stack_data))
#         self.stackLabel.setText(stack_text if stack_text else "Empty Stack")
        
#     def createButtonsLayout(self):
#         self.zero = self.button("0", lambda : self.onClickNumber(0))
#         self.one = self.button("1", lambda : self.onClickNumber(1))
#         self.two = self.button("2", lambda : self.onClickNumber(2))
#         self.three = self.button("3", lambda : self.onClickNumber(3))
#         self.four = self.button("4", lambda : self.onClickNumber(4))
#         self.five = self.button("5", lambda : self.onClickNumber(5))
#         self.six = self.button("6", lambda : self.onClickNumber(6))
#         self.seven = self.button("7", lambda : self.onClickNumber(7))
#         self.eight = self.button("8", lambda : self.onClickNumber(8))
#         self.nine = self.button("9", lambda : self.onClickNumber(9))
#         self.equal = self.button("=", lambda : self.onClickOperator("="))
#         self.plus = self.button("+", lambda : self.onClickOperator("+"))
#         self.minus = self.button("-", lambda : self.onClickOperator("-"))
#         self.multiply = self.button("*", lambda : self.onClickOperator("*"))
#         self.divide = self.button("/", lambda : self.onClickOperator("/"))
        
#         self.vbox = QVBoxLayout()
#         self.stackHbox = QHBoxLayout()
#         self.stackLabel = QLabel("Empty Stack")
#         self.stackHbox.addWidget(self.stackLabel)   
#         self.hbox1 = QHBoxLayout()
#         self.hbox1.addWidget(self.seven)
#         self.hbox1.addWidget(self.eight)
#         self.hbox1.addWidget(self.nine)
#         self.hbox1.addWidget(self.multiply)
#         self.hbox2 = QHBoxLayout()
#         self.hbox2.addWidget(self.four)
#         self.hbox2.addWidget(self.five)
#         self.hbox2.addWidget(self.six)
#         self.hbox2.addWidget(self.divide)
#         self.hbox3 = QHBoxLayout()
#         self.hbox3.addWidget(self.one)
#         self.hbox3.addWidget(self.two)
#         self.hbox3.addWidget(self.three)
#         self.hbox3.addWidget(self.equal)
#         self.hbox4 = QHBoxLayout()
#         self.hbox4.addWidget(self.zero)
#         self.hbox4.addWidget(self.minus)
#         self.hbox4.addWidget(self.plus)
#         self.vbox.addLayout(self.stackHbox)
#         self.vbox.addLayout(self.hbox1)
#         self.vbox.addLayout(self.hbox2)
#         self.vbox.addLayout(self.hbox3)
#         self.vbox.addLayout(self.hbox4)
#         self.setLayout(self.vbox)
