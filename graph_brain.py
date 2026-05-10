import matplotlib.pyplot as plt
from tkinter import messagebox
import pandas as pd


class GraphBrain:
    def __init__(self, file_manage, paragraph_option, get_x, get_y, group2_entry, agg_option):
        self.file_manage = file_manage
        self.paragraph = paragraph_option
        self.get_x = get_x
        self.get_y = get_y
        self.group2_entry = group2_entry
        self.agg_option = agg_option

    def graph_manager(self):
        if self.file_manage.df is None:
            messagebox.showwarning("Warning", "Please choose a file first")
            return

        df = self.file_manage.df

        paragraph = self.paragraph.get()
        get_x = self.get_x.get()
        get_y = self.get_y.get()
        get_group2 = self.group2_entry.get()
        agg_fun = self.agg_option.get()

        if paragraph == "Choose option":
            messagebox.showwarning("Warning", "Please choose a graph type")
            return

        if get_x == "" or get_x == "Enter X column":
            messagebox.showwarning("Warning", "Please enter X column")
            return

        if get_y == "" or get_y == "Enter Y column":
            messagebox.showwarning("Warning", "Please enter Y column")
            return

        if get_x not in df.columns:
            messagebox.showerror("Error", f"{get_x} column not found")
            return

        if get_y not in df.columns:
            messagebox.showerror("Error", f"{get_y} column not found")
            return

        if paragraph == "Scatter Plot":
            df.plot(
                kind="scatter",
                x=get_x,
                y=get_y
            )

            plt.xlabel(get_x)
            plt.ylabel(get_y)
            plt.title(f"Scatter Plot: {get_y} by {get_x}")
            plt.tight_layout()
            plt.show()
            return

        if paragraph == "Histogram":
            df[get_y].plot(kind="hist", bins=20)

            plt.xlabel(get_y)
            plt.ylabel("Frequency")
            plt.title(f"{get_y} Histogram")
            plt.tight_layout()
            plt.show()
            return

        if paragraph == "Pie Chart":
            if agg_fun == "Choose option":
                messagebox.showwarning("Warning", "Please choose aggregation function")
                return

            graph_data = df.groupby(get_x)[get_y].agg(agg_fun)

            graph_data.plot(
                kind="pie",
                autopct="%1.1f%%",
                startangle=90
            )

            plt.ylabel("")
            plt.title(f"Pie Chart: {get_y} by {get_x}")
            plt.tight_layout()
            plt.show()
            return

        if agg_fun == "Choose option":
            messagebox.showwarning("Warning", "Please choose aggregation function")
            return

        if paragraph == "Bar Graph":
            graph_kind = "bar"

        elif paragraph == "Horizontal Bar Graph":
            graph_kind = "barh"

        elif paragraph == "Line Graph":
            graph_kind = "line"

        elif paragraph == "Area Plot":
            graph_kind = "area"

        else:
            messagebox.showwarning("Warning", "This graph type is not supported yet")
            return

        if get_group2 == "" or get_group2 == "Second group optional":
            graph_data = df.groupby(get_x)[get_y].agg(agg_fun)

        else:
            if get_group2 not in df.columns:
                messagebox.showerror("Error", f"{get_group2} column not found")
                return

            graph_data = df.groupby([get_x, get_group2])[get_y].agg(agg_fun)
            graph_data = graph_data.unstack()

        graph_data.plot(kind=graph_kind)

        plt.xlabel(get_x)
        plt.ylabel(get_y)
        plt.title(f"{paragraph}: {get_y} by {get_x}")
        plt.tight_layout()
        plt.show()
