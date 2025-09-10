from calculator import RPNCalculator
from stack import Stack
from PySide6.QtWidgets import QApplication
import sys
from view import MyWidget

if __name__ == '__main__':
    calculator = RPNCalculator(Stack())

    # while True:
    #     a = input("Enter a number or an operator('q' to quit or 's' to show stack)\n")
    #     if(a=='q'):
    #         break
    #     if(a=='s'):
    #         calculator.show_stack()
    #     try:
    #         a_float = float(a)
    #         calculator.stack.push(a_float)
    #     except ValueError:
    #         if(a=='+'):
    #             calculator.add()
    #         elif(a=='-'):
    #             calculator.subtract()
    #         elif(a=='*'):
    #             calculator.multiply()
    #         elif(a=='/'):
    #             calculator.divide()
    # calculator.show_stack()


    app = QApplication(sys.argv)
    widget = MyWidget(calculator)
    widget.show()
    sys.exit(app.exec())