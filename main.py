from calculator import RPNCalculator
from stack import Stack
from PySide6.QtWidgets import QApplication
import sys
from widget import MyWidget
    
# def sum(val1, val2):
#     return val1+val2
# def minus(val1, val2):
#     return val1-val2

# def main():
#     print("RPN Calculator.")

#     stack = Stack()
#     print("Stack length: ", stack.length())
#     while True:
#         a = input("Enter a number or an operator('q' to quit or 's' to show stack)\n")
#         if(a=='q'):
#             break
#         if(a=='s'):
#             print("-- Current Stack --")
#             print(stack.dump())
#         try:
#             a_float = float(a)
#             stack.push(a_float)
#         except ValueError:
#             if(a=='+'):
#                 if (stack.length() >= 2):
#                     v1 = stack.pop()
#                     v2 = stack.pop()
#                     v3 = sum(v1, v2)
#                     print("Sum = ",v3)
#                     stack.push(v3)
#                 else:
#                     print("Stack with insufficient numbers")
#             if(a=='-'):
#                 if (stack.length() >= 2):
#                     v1 = stack.pop()
#                     v2 = stack.pop()
#                     v3 = minus(v2, v1)
#                     print("Minus = ",v3)
#                     stack.push(v3)
#                 else:
#                     print("Stack with insufficient numbers")
#             if(a=='*'):
#                 if (stack.length() >= 2):
#                     v1 = stack.pop()
#                     v2 = stack.pop()
#                     v3 = v1 * v2
#                     print("Multiply = ",v3)
#                     stack.push(v3)
#                 else:
#                     print("Stack with insufficient numbers")
#             if(a=='/'):
#                 if (stack.length() >= 2):
#                     v1 = stack.pop()
#                     v2 = stack.pop()
#                     if v1 != 0:
#                         v3 = v2 / v1
#                         print("Divide = ",v3)
#                         stack.push(v3)
#                     else:
#                         print("Division by zero error")
#                 else:
#                     print("Stack with insufficient numbers")
#     print(stack.dump())

if __name__ == '__main__':
    calculator = RPNCalculator(Stack())

    while True:
        a = input("Enter a number or an operator('q' to quit or 's' to show stack)\n")
        if(a=='q'):
            break
        if(a=='s'):
            calculator.show_stack()
        try:
            a_float = float(a)
            calculator.stack.push(a_float)
        except ValueError:
            if(a=='+'):
                calculator.add()
            elif(a=='-'):
                calculator.subtract()
            elif(a=='*'):
                calculator.multiply()
            elif(a=='/'):
                calculator.divide()
    calculator.show_stack()




app = QApplication(sys.argv)
widget = MyWidget()
widget.show()
sys.exit(app.exec())