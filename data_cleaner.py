import pandas as pd
from tkinter import messagebox

class DataCleaner:
    def __init__(self, file_manage):
        self.file_manage = file_manage

    def clean_data(self):
        if self.file_manage.df is None:
            messagebox.showwarning("Warning", "Please choose a file first")
            return

        df = self.file_manage.df.drop_duplicates().copy()
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        for column in df.columns:
            if pd.api.types.is_numeric_dtype(df[column]):
                df[column] = df[column].fillna(df[column].median())
            else:
                df[column] = df[column].fillna("Unknown")

            if "date" in column.lower():
                df[column] = pd.to_datetime(df[column], errors="coerce")

        for column in df.columns:
            if df[column].dtype == "object":
                converted_column = pd.to_numeric(df[column], errors="coerce")
                success_rate = converted_column.notna().mean()

                if success_rate >= 0.8:
                    df[column] = converted_column

        self.file_manage.df = df

        messagebox.showinfo("Success", "Data cleaned successfully")