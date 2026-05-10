import tkinter as tk
from file_manage import ChooseFile
from check_info import CheckInfo
from data_cleaner import DataCleaner
from graph_brain import GraphBrain


def main():
    bg_color = "#112342"
    txt_color = "#F1F5F9"

    root = tk.Tk()
    root.title("CSV & Excel Data Cleaner")
    root.geometry("350x500")
    root.config(bg=bg_color)

    label = tk.Label(
        root,
        text="Choose File",
        font=("Lucida Handwriting", 14, "bold"),
        bg=bg_color,
        fg=txt_color
    )
    label.place(x=35, y=50)

    path_entry = tk.Entry(root, width=28)
    path_entry.place(x=35, y=100)

    file_manage = ChooseFile(path_entry)
    info_manager = CheckInfo(file_manage, root)
    data_cleaner = DataCleaner(file_manage)

    choose_file_btn = tk.Button(root, text="Choose File", command=file_manage.choose_file)
    choose_file_btn.place(x=230, y=99)

    see_info = tk.Button(root, text="See Data Info", command=info_manager.data_info)
    see_info.place(x=90, y=145)

    clean_data = tk.Button(root, text="Clean Data", command=data_cleaner.clean_data)
    clean_data.place(x=180, y=145)

    paragraph_label = tk.Label(
        root,
        text="Choose Paragraph:",
        font=("Lucida Handwriting", 13, "bold"),
        bg=bg_color,
        fg=txt_color
    )
    paragraph_label.place(x=35, y=185)

    paragraph_option = tk.StringVar()
    paragraph_option.set("Choose option")

    graph_dropdown = tk.OptionMenu(
        root,
        paragraph_option,
        "Line Graph",
        "Bar Graph",
        "Horizontal Bar Graph",
        "Histogram",
        "Scatter Plot",
        "Pie Chart",
        "Box Plot",
        "Area Plot",
        "Density Plot",
        "Hexbin Plot"
    )
    graph_dropdown.config(width=30)
    graph_dropdown.place(x=35, y=230)

    guide_label = tk.Label(
        root,
        text="Write X and Y exactly according to the column names",
        font=("Calibri", 10, "bold"),
        fg=txt_color,
        bg=bg_color
    )
    guide_label.place(x=35, y=270)

    x_entry = tk.Entry(root, width=20)
    x_entry.insert(0, "Enter X column")
    x_entry.place(x=35, y=300)

    y_entry = tk.Entry(root, width=20)
    y_entry.insert(0, "Enter Y column")
    y_entry.place(x=170, y=300)

    group2_entry = tk.Entry(root, width=20)
    group2_entry.insert(0, "Second group optional")
    group2_entry.place(x=35, y=330)

    choose_agg_fun = tk.Label(
        root,
        text="Choose Aggregation Function:",
        font=("Lucida Handwriting", 11, "bold"),
        bg=bg_color,
        fg=txt_color
    )
    choose_agg_fun.place(x=35, y=360)

    agg_option = tk.StringVar()
    agg_option.set("Choose option")

    agg_dropdown = tk.OptionMenu(
        root,
        agg_option,
        "mean",
        "median",
        "sum",
        "count",
        "max",
        "min"
    )
    agg_dropdown.config(width=30)
    agg_dropdown.place(x=35, y=400)

    graph_manager = GraphBrain(
        file_manage,
        paragraph_option,
        x_entry,
        y_entry,
        group2_entry,
        agg_option
    )

    show_graph_btn = tk.Button(
        root,
        text="Show Graph",
        command=graph_manager.graph_manager
    )
    show_graph_btn.place(x=60, y=450)

    download_file = tk.Button(
        root,
        text="Export Cleaned File",
        command=file_manage.export_cleaned_file
    )
    download_file.place(x=160, y=450)

    root.mainloop()


if __name__ == "__main__":
    main()