from calculator import RPNCalculator
from stack import Stack
from PySide6.QtWidgets import QApplication
import sys
from view import MyWidget

if __name__ == '__main__':
    calculator = RPNCalculator(Stack())
    app = QApplication(sys.argv)
    widget = MyWidget(calculator)
    widget.show()
    sys.exit(app.exec())