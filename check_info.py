import tkinter as tk
from tkinter import messagebox
import io

class CheckInfo:
    def __init__(self,file_manage, root):
        self.file_manage = file_manage
        self.root = root

    def data_info(self):
        df = self.file_manage.df
        if df is None:
            messagebox.showwarning("Warning", "Please choose a file first")
            return
        info_window = tk.Toplevel(self.root)
        info_window.title("Data Info")
        info_window.geometry("550x450")

        buffer = io.StringIO()

        df.info(buf=buffer)

        buffer.write("\n\n\n")
        buffer.write("*" * 130)
        buffer.write("\n\n\n")
        buffer.write("Missing Values:\n\n")
        buffer.write(str(df.isnull().sum()))

        buffer.write("\n\n\n")
        buffer.write("*" * 130)
        buffer.write("\n\n\n")
        buffer.write("Duplicated Values:\n\n")
        buffer.write(str(df.duplicated().sum()))
        print(df.isnull().sum())

        info_text = buffer.getvalue()

        text_box = tk.Text(info_window, width=80, height=25)
        text_box.pack(padx=10, pady=10)

        text_box.insert(tk.END, info_text)
        text_box.config(state="disabled")
