import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox


class ChooseFile:
    def __init__(self, path_entry):
        self.df = None
        self.path_entry = path_entry

    def choose_file(self):
        file_path = filedialog.askopenfilename(
            title="Choose CSV or Excel file",
            filetypes=[
                ("Data files", "*.csv *.xlsx *.xls"),
                ("CSV files", "*.csv"),
                ("Excel files", "*.xlsx *.xls")
            ]
        )

        if file_path:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, file_path)

            if file_path.endswith(".csv"):
                self.df = pd.read_csv(file_path)

            elif file_path.endswith(".xlsx") or file_path.endswith(".xls"):
                self.df = pd.read_excel(file_path)

            else:
                messagebox.showerror("Error", "Unsupported file type")

    def export_cleaned_file(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Please choose a file first")
            return

        save_path = filedialog.asksaveasfilename(
            title="Save cleaned file",
            defaultextension=".csv",
            filetypes=[
                ("CSV files", "*.csv"),
                ("Excel files", "*.xlsx")
            ]
        )

        if save_path:
            if save_path.endswith(".csv"):
                self.df.to_csv(save_path, index=False)

            elif save_path.endswith(".xlsx"):
                self.df.to_excel(save_path, index=False)

            messagebox.showinfo("Success", "Cleaned file saved successfully")