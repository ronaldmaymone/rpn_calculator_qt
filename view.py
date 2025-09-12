from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout,QLineEdit, QPushButton, QHBoxLayout
from calculator import RPNCalculator


class MyWidget(QWidget):
    def __init__(self, calculator : RPNCalculator):
        super(MyWidget,self).__init__()
        self.setGeometry(100,100,200,50)
        self.setWindowTitle("RPN Calculator")
        self.calculator = calculator
        self.numberInput = ""

        self.createButtonsLayout()

    def button(self,text,onClick:callable):
        button = QPushButton(text)
        button.clicked.connect(onClick)
        return button
    
    def onClickNumber(self,number):
        self.numberInput += number
        self.updateDisplay()

    def onClickOperator(self,operator):
        if operator == "+":
            self.calculator.add()
        elif operator == "-":
            self.calculator.subtract()
        elif operator == "*":
            self.calculator.multiply()
        elif operator == "/":
            self.calculator.divide()
        elif operator == "=":
            pass
        self.updateDisplay()

    def onClickPush(self):
        if self.numberInput:
            try:
                number = float(self.numberInput)
                self.calculator.stack.push(number)
                self.numberInput = ""
            except ValueError:
                print(f"Error: Invalid number '{self.numberInput}'")
        self.updateDisplay()
    
    def updateDisplay(self):
        self.inputLabel.setText(self.numberInput)
        stackData = self.calculator.dump_stack()
        stackText = "-".join(map(str, stackData))
        self.stackLabel.setText(stackText if stackText else "Empty Stack")
        
    def createButtonsLayout(self):

        # Numbers Buttons
        self.zero = self.button("0", lambda : self.onClickNumber("0"))
        self.one = self.button("1", lambda : self.onClickNumber("1"))
        self.two = self.button("2", lambda : self.onClickNumber("2"))
        self.three = self.button("3", lambda : self.onClickNumber("3"))
        self.four = self.button("4", lambda : self.onClickNumber("4"))
        self.five = self.button("5", lambda : self.onClickNumber("5"))
        self.six = self.button("6", lambda : self.onClickNumber("6"))
        self.seven = self.button("7", lambda : self.onClickNumber("7"))
        self.eight = self.button("8", lambda : self.onClickNumber("8"))
        self.nine = self.button("9", lambda : self.onClickNumber("9"))

        # Operators Buttons
        self.equal = self.button("=", lambda : self.onClickOperator("="))
        self.plus = self.button("+", lambda : self.onClickOperator("+"))
        self.minus = self.button("-", lambda : self.onClickOperator("-"))
        self.multiply = self.button("*", lambda : self.onClickOperator("*"))
        self.divide = self.button("/", lambda : self.onClickOperator("/"))

        #Add to Stack Button
        self.addToStack = self.button("Push", lambda : self.onClickPush())

        #Outer VBox
        self.vbox = QVBoxLayout()

        #Number input HBox
        self.inputHBox = QHBoxLayout()
        self.inputLabel = QLabel("0")
        self.inputHBox.addWidget(self.inputLabel)

        #Stack viewer HBox
        self.stackHbox = QHBoxLayout()
        self.stackLabel = QLabel("Empty Stack")
        self.stackHbox.addWidget(self.stackLabel)

        #Input and Stack viewer HBox (Display)
        self.displayHBox = QHBoxLayout()
        self.displayHBox.addLayout(self.inputHBox)
        self.displayHBox.addLayout(self.stackHbox)

        #First buttons line
        self.hbox1 = QHBoxLayout()
        self.hbox1.addWidget(self.seven)
        self.hbox1.addWidget(self.eight)
        self.hbox1.addWidget(self.nine)
        self.hbox1.addWidget(self.addToStack)

        #Second buttons line
        self.hbox2 = QHBoxLayout()
        self.hbox2.addWidget(self.four)
        self.hbox2.addWidget(self.five)
        self.hbox2.addWidget(self.six)
        self.hbox2.addWidget(self.multiply)
        

        #Third buttons line
        self.hbox3 = QHBoxLayout()
        self.hbox3.addWidget(self.one)
        self.hbox3.addWidget(self.two)
        self.hbox3.addWidget(self.three)
        self.hbox3.addWidget(self.divide)

        #Forth buttons line
        self.hbox4 = QHBoxLayout()
        self.hbox4.addWidget(self.zero)
        self.hbox4.addWidget(self.minus)
        self.hbox4.addWidget(self.plus)

        #Adding all layouts to Outer VBox
        self.vbox.addLayout(self.displayHBox)
        self.vbox.addLayout(self.hbox1)
        self.vbox.addLayout(self.hbox2)
        self.vbox.addLayout(self.hbox3)
        self.vbox.addLayout(self.hbox4)
        self.setLayout(self.vbox)
