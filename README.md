# 📊 CSV & Excel Data Cleaner & Visualizer

A desktop data cleaning and visualization application built with **Python**, **Tkinter**, **pandas**, and **matplotlib**.

This application allows users to upload CSV or Excel files, inspect the dataset, clean the data automatically, generate graphs dynamically, and export the cleaned dataset.

---

# 🚀 Project Overview

This project was built to simulate a real-world data analysis workflow inside a desktop application.

Instead of cleaning data manually using code, the user can interact with a graphical interface that performs the cleaning and visualization process automatically.

The application combines:

- 🐍 Python programming
- 🖥️ GUI development with Tkinter
- 📊 Data analysis with pandas
- 📈 Data visualization with matplotlib
- 🧹 Data cleaning workflows
- 📂 CSV & Excel file handling

---

# ✨ Main Features

## 📂 Upload CSV & Excel Files

The user can upload datasets directly from the computer using a graphical file picker.

### Supported file types:

- `.csv`
- `.xlsx`
- `.xls`

After selecting a file, the dataset is automatically loaded into a pandas DataFrame.

---

## 🔍 Dataset Information System

The application allows users to inspect the uploaded dataset before cleaning or visualization.

The user can view:

- 📏 Number of rows
- 📏 Number of columns
- 🧾 Column names
- 🔢 Data types
- ❓ Missing values
- 🏗️ General dataset structure

This helps users better understand the quality and structure of their data.

---

# 🧹 Automatic Data Cleaning

The application performs several automatic cleaning operations using pandas.

The goal is not only to clean the dataset, but also to prepare it for analysis and visualization.

---

## 🗑️ Remove Duplicate Rows

Duplicate rows are automatically removed from the dataset.

This prevents repeated records from affecting calculations and graphs.

---

## ❓ Handle Missing Values (NaN)

The application automatically handles missing values.

### Numeric columns

Missing numeric values are filled using the column median.

Example:

```text
NaN → 150
```

### Text columns

Missing text values are replaced with:

```text
Unknown
```

This prevents errors during analysis and graph creation.

---

## 🧼 Clean Column Names

The application standardizes column names to make them easier to use.

### Cleaning operations:

- Remove unnecessary spaces
- Convert to lowercase
- Replace spaces with underscores

Example:

```text
Customer Name
```

becomes:

```text
customer_name
```

This helps avoid errors when selecting columns for graphs and analysis.

---

## ✂️ Remove Extra Spaces From Text Values

Text values are cleaned by removing unnecessary spaces.

Example:

```text
"  Israel  "
```

becomes:

```text
"Israel"
```

This prevents situations where values look identical but are treated differently because of hidden spaces.

Example before cleaning:

```text
"Israel"
" Israel "
```

After cleaning:

```text
"Israel"
```

---

## 🔡 Normalize Text Formatting

The application can standardize text formatting.

Example:

```text
"Male"
"male"
" MALE "
```

can become:

```text
"male"
```

This improves grouping accuracy and prevents duplicated categories.

---

## 🔄 Automatic Data Type Conversion

Many real-world datasets contain numeric values stored incorrectly as text (`object`).

Example:

```text
"100"
"250"
"400"
```

Instead of:

```text
int
```

the dataset may incorrectly store them as:

```text
object
```

The application attempts to detect these situations and convert columns into proper numeric types.

### Supported conversions:

- object → int
- object → float

This improves:

- 📊 Aggregations
- 📈 Graph accuracy
- ➗ Mathematical calculations
- 📉 Statistical analysis

---

## 📅 Date Detection & Conversion

The application attempts to detect date-related columns automatically.

Example:

```text
"2025-01-15"
```

can be converted into:

```text
datetime
```

This makes date columns easier to work with inside pandas and improves data consistency during analysis and visualization.

This is especially useful for datasets containing:

- sales data
- transactions
- customer activity
- order history

---

# 📊 Dynamic Data Visualization System

One of the main features of the application is the graph generation system.

The user can create graphs dynamically without writing code.

---

## ⚙️ User Graph Controls

The user can choose:

- 📈 Graph type
- 🧾 X-axis column
- 🔢 Y-axis column
- 🧩 Optional second grouping column
- 🧮 Aggregation function

This allows the application to work with many different datasets.

---

# 📈 Supported Graph Types

The application supports multiple visualization types:

- 📉 Line Graph
- 📊 Bar Graph
- 📊 Horizontal Bar Graph
- 📈 Histogram
- 🔵 Scatter Plot
- 🥧 Pie Chart
- 📦 Box Plot
- 🌊 Area Plot
- 📈 Density Plot
- 🔷 Hexbin Plot

---

# 🧮 Aggregation Functions

Supported aggregation functions:

- mean
- median
- sum
- count
- max
- min

Examples:

- Total sales by product line
- Average salary by department
- Number of orders by country
- Maximum profit by category

---

# 🧩 Optional Second Grouping

The application supports an optional second grouping column.

This allows users to compare data by two categories instead of one.

### Example:

```text
X column: product_line
Y column: sales
Second group: deal_size
Aggregation: sum
```

This can create grouped or stacked-style visualizations.

---

# 📌 Example Use Cases

## 📊 Total Sales by Product Line

```text
Graph type: Bar Graph
X column: product_line
Y column: sales
Aggregation: sum
```

---

## 📈 Sales Comparison Between Categories

```text
Graph type: Horizontal Bar Graph
X column: category
Y column: revenue
Aggregation: mean
```

---

## 🥧 Orders by Country

```text
Graph type: Pie Chart
X column: country
Y column: order_id
Aggregation: count
```

---

## 📉 Average Salary by Department

```text
Graph type: Bar Graph
X column: department
Y column: salary
Aggregation: mean
```

---

# 💾 Export & Download Cleaned Dataset

After cleaning the dataset, the user can export and download the cleaned file directly from the application.

This allows the cleaned data to be used later in:

- 📊 Tableau
- 📈 Power BI
- 🐍 pandas
- 📑 Excel
- 📉 Other analytics tools

The export feature makes the application practical for real-world workflows.

---

# 🛠️ Technologies Used

- 🐍 Python
- 🖥️ Tkinter
- 📊 pandas
- 📈 matplotlib
- 📂 openpyxl
- 🌐 Git
- 💻 GitHub

---

# 📁 Project Structure

```text
project-folder/
│
├── main.py
├── file_manage.py
├── check_info.py
├── data_cleaner.py
├── graph_brain.py
├── README.md
└── requirements.txt
```

---

# ▶️ How to Run the Project

## 1️⃣ Clone the repository

```bash
git clone YOUR_REPOSITORY_LINK
```

---

## 2️⃣ Enter the project folder

```bash
cd YOUR_PROJECT_FOLDER
```

---

## 3️⃣ Create a virtual environment

```bash
python -m venv .venv
```

---

## 4️⃣ Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

---

## 5️⃣ Install required libraries

```bash
pip install -r requirements.txt
```

---

## 6️⃣ Run the application

```bash
python main.py
```

---

# 🌐 How to Upload the Project to GitHub

## 1️⃣ Create requirements.txt

Inside the PyCharm terminal:

```bash
pip freeze > requirements.txt
```

---

## 2️⃣ Initialize Git

```bash
git init
```

---

## 3️⃣ Add all files

```bash
git add .
```

---

## 4️⃣ Create the first commit

```bash
git commit -m "Initial commit"
```

---

## 5️⃣ Create a GitHub repository

On GitHub:

- Click **New**
- Choose a repository name
- Select **Public**
- Click **Create repository**

---

## 6️⃣ Connect the project to GitHub

```bash
git remote add origin YOUR_REPOSITORY_LINK
```

Example:

```bash
git remote add origin https://github.com/your-username/your-repository-name.git
```

---

## 7️⃣ Rename branch to main

```bash
git branch -M main
```

---

## 8️⃣ Push the project

```bash
git push -u origin main
```

After this step, the project will appear on GitHub.

---

# 📚 What I Learned

During this project, I practiced:

- Building desktop applications with Tkinter
- Working with pandas DataFrames
- Cleaning and transforming datasets
- Handling CSV and Excel files
- Detecting missing values
- Converting data types
- Working with datetime columns
- Creating graphs dynamically
- Using aggregation functions
- Exporting cleaned datasets
- Organizing Python projects
- Using Git & GitHub

---

# 🚀 Future Improvements

Possible future upgrades:

- 🎨 Modern UI redesign
- 🖱️ Drag & drop file upload
- 📋 Data preview table
- 📷 Export graphs as images
- 🌙 Dark/Light mode
- 🌐 Streamlit web version
- 🌍 Flask/Django web version
- 🤖 Machine learning integration
- 📑 Automatic data quality reports

---

# 📸 Screenshots

Screenshots can be added here later.

Example:

```markdown
![App Screenshot](images/app.png)
```

---

# 📌 Summary

This project is a complete desktop application for:

- 📂 Uploading datasets
- 🧹 Cleaning data automatically
- 📊 Creating visualizations dynamically
- 📈 Performing aggregations
- 💾 Exporting cleaned datasets

The project combines GUI development, data analysis, data cleaning, and visualization into one practical Python application suitable for a portfolio project.