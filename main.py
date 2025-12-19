# main.py
import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon 
from src.ui_main import MainWindow  # GUI modulu

def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):  # .exe üçün
        return os.path.join(sys._MEIPASS, filename)
    else:  # .py run zamanı
        return os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "src", "..")), filename)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("student.ico")) 
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
