# src/ui_main.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QComboBox, QFileDialog, QTextEdit, QGraphicsDropShadowEffect,
    QListWidget, QListWidgetItem, QAbstractItemView, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import seaborn as sns
from src.data_engine import DataEngine
from PySide6.QtGui import QIcon
import sys
import os

def resource_path(filename):
    """
    Hər iki halda (py run və PyInstaller exe) resurs yolunu qaytarır.
    """
    if hasattr(sys, "_MEIPASS"):  # PyInstaller exe üçün
        return os.path.join(sys._MEIPASS, filename)
    else:  # Normal .py run zamanı
        # Layihənin əsas qovluğunu tapırıq
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        return os.path.join(base_path, filename)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tələbə Analiz Sistemi")
        self.setWindowIcon(QIcon(resource_path("student.ico")))
        self.setGeometry(100, 100, 1200, 700)

        # ------------------------
        # Data engine
        # ------------------------
        self.engine = DataEngine()
        self.current_file_path = None

        # ------------------------
        # Language support
        # ------------------------
        self.translations = {
            "AZ": {
                "file_button": "Excel Faylını Yüklə",
                "sheet_label": "Səhifə Seç:",
                "x_label": "X Sütunu:",
                "y_label": "Y Sütunu:",
                "chart_label": "Qrafik Tipi:",
                "plot_button": "Analiz Et 🔬",
                "about_button": "Haqqımda",
                "about_text": "Tələbə Analiz Sistemi v1.0\nMüəllif: Orxan Əsgərli\nGitHub: https://github.com/OrkhanAsgarli \nWeb-Site: https://orkhanasgarli.github.io/My-Website",
                "charts": ["Sütun", "Horizontal Bar", "Xətti", "Qutu Sxemi", "Violin", "Scatter", "Histogram"]
            },
            "TR": {
                "file_button": "Excel Dosyasını Yükle",
                "sheet_label": "Sayfa Seç:",
                "x_label": "X Sütunu:",
                "y_label": "Y Sütunu:",
                "chart_label": "Grafik Tipi:",
                "plot_button": "Analiz Et 🔬",
                "about_button": "Hakkında",
                "about_text": "Öğrenci Analiz Sistemi v1.0\nGeliştirici: Orhan Asgarli\nGitHub: https://github.com/OrkhanAsgarli \nWeb-Site: https://orkhanasgarli.github.io/My-Website",
                "charts": ["Sütun", "Yatay Bar", "Çizgi", "Kutu Grafiği", "Violin", "Scatter", "Histogram"]
            },
            "EN": {
                "file_button": "Load Excel File",
                "sheet_label": "Select Sheet:",
                "x_label": "X Column:",
                "y_label": "Y Column:",
                "chart_label": "Chart Type:",
                "plot_button": "Analyze 🔬",
                "about_button": "About",
                "about_text": "Student Analysis System v1.0\nAuthor: Orkhan Asgarli\nGitHub: https://github.com/OrkhanAsgarli \nWeb-Site: https://orkhanasgarli.github.io/My-Website",
                "charts": ["Bar", "Horizontal Bar", "Line", "Boxplot", "Violin", "Scatter", "Histogram"]
            },
            "RU": {
                "file_button": "Загрузить Excel",
                "sheet_label": "Выбрать лист:",
                "x_label": "X Столбец:",
                "y_label": "Y Столбец:",
                "chart_label": "Тип графика:",
                "plot_button": "Анализировать 🔬",
                "about_button": "О программе",
                "about_text": "Система анализа студентов v1.0\nАвтор: Орхан Асгарли\nGitHub: https://github.com/OrkhanAsgarli \nВеб-сайт: https://orkhanasgarli.github.io/My-Website",
                "charts": ["Столбчатая", "Горизонтальная", "Линия", "Ящик с усами", "Скрипка", "Точечная", "Гистограмма"]
            }
        }
        self.current_lang = "AZ"

        # ------------------------
        # Main layout
        # ------------------------
        self.main_layout = QHBoxLayout()
        self.setLayout(self.main_layout)

        # ------------------------
        # Left panel (controls)
        # ------------------------
        self.control_layout = QVBoxLayout()

        # Buttons & Comboboxes
        self.file_button = QPushButton()
        self.sheet_combo = QComboBox()
        self.x_combo = QComboBox()
        self.y_list = QListWidget()
        self.y_list.setSelectionMode(QAbstractItemView.MultiSelection)
        self.chart_combo = QComboBox()
        self.plot_button = QPushButton()
        self.stats_text = QTextEdit()
        self.stats_text.setReadOnly(True)
        self.stats_text.setFixedHeight(200)
        self.about_button = QPushButton()

        # Labels
        label_font = QFont()
        label_font.setPointSize(14)
        label_font.setBold(True)
        self.sheet_label = QLabel()
        self.sheet_label.setFont(label_font)
        self.x_label = QLabel()
        self.x_label.setFont(label_font)
        self.y_label = QLabel()
        self.y_label.setFont(label_font)
        self.chart_label = QLabel()
        self.chart_label.setFont(label_font)

        # Language selector
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["AZ","TR","EN","RU"])
         

        self.top_bar = QHBoxLayout()
        self.top_bar.addWidget(self.about_button)
        self.top_bar.addStretch()
        
        self.control_layout.addLayout(self.top_bar)


        # Add widgets to control_layout
        self.control_layout.addWidget(self.lang_combo)
        self.control_layout.addWidget(self.file_button)
        self.control_layout.addWidget(self.sheet_label)
        self.control_layout.addWidget(self.sheet_combo)
        self.control_layout.addWidget(self.x_label)
        self.control_layout.addWidget(self.x_combo)
        self.control_layout.addWidget(self.y_label)
        self.control_layout.addWidget(self.y_list)
        self.control_layout.addWidget(self.chart_label)
        self.control_layout.addWidget(self.chart_combo)
        self.control_layout.addWidget(self.plot_button)
        
        self.control_layout.addWidget(self.stats_text)
        self.control_layout.addStretch()

        # Shadow effect
        self.control_panel_widget = QWidget()
        self.control_panel_widget.setLayout(self.control_layout)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setXOffset(3)
        shadow.setYOffset(3)
        shadow.setColor(Qt.black)
        self.control_panel_widget.setGraphicsEffect(shadow)

        # ------------------------
        # Right panel (plot)
        # ------------------------
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)

        # Add panels
        self.main_layout.addWidget(self.control_panel_widget, 1)
        self.main_layout.addWidget(self.canvas, 4)

        # ------------------------
        # Styles
        # ------------------------
        button_style = """
        QPushButton { background-color: #0088ff; color: white; border-radius: 5px; padding: 8px 16px; font-weight: bold; font-size: 18px; }
        QPushButton:hover { background-color: #005bbb; }
        """
        combo_style = """
        QComboBox { border: 2px solid gray; border-radius: 5px; padding: 2px 8px; font-size: 16px; }
        QComboBox:hover { border: 2px solid #0088ff; }
        QComboBox::drop-down { width: 0px; border: none; }
        """
        self.file_button.setStyleSheet(button_style)
        self.plot_button.setStyleSheet(button_style)
        self.about_button.setStyleSheet(button_style)
        self.sheet_combo.setStyleSheet(combo_style)
        self.x_combo.setStyleSheet(combo_style)
        self.y_list.setStyleSheet(combo_style)
        self.chart_combo.setStyleSheet(combo_style)
        self.lang_combo.setStyleSheet(combo_style)

        # ------------------------
        # Signals
        # ------------------------
        self.file_button.clicked.connect(self.load_file)
        self.sheet_combo.currentTextChanged.connect(self.select_sheet)
        self.x_combo.currentTextChanged.connect(self.update_y_list)
        self.plot_button.clicked.connect(self.plot_chart)
        self.lang_combo.currentTextChanged.connect(self.change_language)
        self.about_button.clicked.connect(self.show_about)

        # Initial language
        self.set_language(self.current_lang)

    # ------------------------
    # Language methods
    # ------------------------
    def set_language(self, lang):
        self.current_lang = lang
        t = self.translations.get(lang, self.translations["AZ"])
        self.file_button.setText(t["file_button"])
        self.sheet_label.setText(t["sheet_label"])
        self.x_label.setText(t["x_label"])
        self.y_label.setText(t["y_label"])
        self.chart_label.setText(t["chart_label"])
        self.plot_button.setText(t["plot_button"])
        self.about_button.setText(t["about_button"])
        # Update chart combo
        self.chart_combo.clear()
        self.chart_combo.addItems(t["charts"])

    def change_language(self, lang):
        self.set_language(lang)

    # ------------------------
    # File & Sheet
    # ------------------------
    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open Excel File", "", "Excel Files (*.xlsx)")
        if file_path:
            self.current_file_path = file_path
            try:
                if self.engine.load_excel(file_path):
                    self.sheet_combo.clear()
                    self.sheet_combo.addItems(self.engine.sheet_names)
            except Exception as e:
                QMessageBox.critical(self, "Xəta", f"Excel faylı oxunmadı!\n{str(e)}")

    def select_sheet(self, sheet_name):
        if sheet_name:
            if self.engine.select_sheet(sheet_name):
                self.update_x_combo()
                self.update_y_list()

    # ------------------------
    # X/Y combo & Y list
    # ------------------------
    def update_x_combo(self):
        df = self.engine.get_df()
        if df is None:
            return
        y_selected = [item.text() for item in self.y_list.selectedItems()]
        self.x_combo.blockSignals(True)
        self.x_combo.clear()
        x_options = [col for col in df.columns if col not in y_selected]
        self.x_combo.addItems(x_options)
        self.x_combo.blockSignals(False)

    def update_y_list(self):
        df = self.engine.get_df()
        if df is None:
            return
        x_selected = self.x_combo.currentText()
        y_selected = [item.text() for item in self.y_list.selectedItems()]
        self.y_list.blockSignals(True)
        self.y_list.clear()
        for col in df.columns:
            if col != x_selected:
                item = QListWidgetItem(col)
                if col in y_selected:
                    item.setSelected(True)
                self.y_list.addItem(item)
        self.y_list.blockSignals(False)

    # ------------------------
    # Plot chart
    # ------------------------
    def plot_chart(self):
        import pandas as pd
        import seaborn as sns

        x_col = self.x_combo.currentText()
        y_cols = [item.text() for item in self.y_list.selectedItems()]
        chart_type = self.chart_combo.currentText()
        df = self.engine.get_df()
        if df is None or not x_col or not y_cols:
            return

        # Map all language chart names to Seaborn function
        chart_map = {
            "Sütun":"barplot","Horizontal Bar":"barplot","Xətti":"lineplot","Qutu Sxemi":"boxplot",
            "Violin":"violinplot","Scatter":"scatterplot","Histogram":"histplot",
            "Yatay Bar":"barplot","Çizgi":"lineplot","Kutu Grafiği":"boxplot",
            "Bar":"barplot","Line":"lineplot","Boxplot":"boxplot",
            "Столбчатая":"barplot","Горизонтальная":"barplot","Линия":"lineplot","Ящик с усами":"boxplot",
            "Скрипка":"violinplot","Точечная":"scatterplot","Гистограмма":"histplot"
        }

        self.figure.clear()
        ax = self.figure.add_subplot(111)

        for y_col in y_cols:
            func = chart_map.get(chart_type)
            if func=="barplot":
                if chart_type in ["Horizontal Bar","Yatay Bar","Горизонтальная"]:
                    sns.barplot(y=x_col, x=y_col, data=df, ax=ax, palette="Set2")
                else:
                    sns.barplot(x=x_col, y=y_col, data=df, ax=ax, palette="Set2")
            elif func=="lineplot":
                sns.lineplot(x=x_col, y=y_col, data=df, marker="o", ax=ax, label=y_col)
            elif func=="boxplot":
                sns.boxplot(x=x_col, y=y_col, data=df, ax=ax, palette="Set3")
            elif func=="violinplot":
                sns.violinplot(x=x_col, y=y_col, data=df, ax=ax, palette="Pastel1")
            elif func=="scatterplot":
                sns.scatterplot(x=x_col, y=y_col, data=df, hue=y_col, ax=ax, s=100)
            elif func=="histplot":
                sns.histplot(df[y_col], bins=10, kde=True, ax=ax, color="#5A9")

        ax.set_title(f"{chart_type} - {', '.join(y_cols)} by {x_col}")
        ax.legend(title="Y Columns")
        self.canvas.draw()

        # Statistics with highlighting
        stats = df.groupby(x_col)[y_cols].agg(['mean','max','min','std']).round(2)
        html = "<table border='1' cellpadding='4'>"
        html += f"<tr><th>{x_col}</th>"
        for y in y_cols:
            html += f"<th colspan='4'>{y}</th>"
        html += "</tr><tr><td></td>"
        for _ in y_cols:
            html += "<th>Mean</th><th>Max</th><th>Min</th><th>Std</th>"
        html += "</tr>"

        for idx, row in stats.iterrows():
            html += f"<tr><td>{idx}</td>"
            for y in y_cols:
                mean_color = "red" if row[(y,'mean')] < 50 else "green"
                html += f"<td><span style='color:{mean_color}'>{row[(y,'mean')]}</span></td>"
                html += f"<td>{row[(y,'max')]}</td><td>{row[(y,'min')]}</td><td>{row[(y,'std')]}</td>"
            html += "</tr>"
        html += "</table>"
        self.stats_text.setHtml(html)

    # ------------------------
    # About dialog
    # ------------------------
    def show_about(self):
     t = self.translations[self.current_lang]
     QMessageBox.information(
        self,
        t["about_button"],
        f"<h2>{t['about_text'].replace(chr(10), '<br>')}</h2>"
    )   
