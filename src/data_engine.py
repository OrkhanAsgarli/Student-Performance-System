# src/data_engine.py
import pandas as pd
import numpy as np

class DataEngine:
    def __init__(self):
        self.df = None
        self.sheet_names = []
        self.current_file_path = None

    def load_excel(self, file_path):
        """Excel faylını yükləyir və sheet adlarını qaytarır"""
        try:
            self.current_file_path = file_path
            xls = pd.ExcelFile(file_path, engine='openpyxl')
            self.sheet_names = xls.sheet_names
            return True
        except Exception as e:
            print(f"Excel oxuma xətası: {e}")
            return False

    def select_sheet(self, sheet_name):
        """Seçilmiş sheet-dən DataFrame yaradır"""
        if not self.current_file_path:
            print("Fayl seçilməyib!")
            return False
        try:
            self.df = pd.read_excel(self.current_file_path, sheet_name=sheet_name, engine='openpyxl')
            return True
        except Exception as e:
            print(f"Sheet oxuma xətası: {e}")
            return False

    def detect_columns(self):
        """Score (numerik) və Category (string) sütunlarını avtomatik tapır"""
        if self.df is None:
            return [], []

        score_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        category_cols = self.df.select_dtypes(include=[object]).columns.tolist()
        return score_cols, category_cols

    def get_df(self):
        """Hazırki DataFrame-i qaytarır"""
        return self.df
