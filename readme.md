# CSV to SQL Converter GUI - Documentation

## 📦 Project Overview

This application provides a graphical interface to convert inventory data from a CSV file into SQL `INSERT` statements, compatible with either **Microsoft SQL Server (MSSQL)** or **MySQL** syntax. The output can be previewed live and downloaded as a `.sql` file.

Built with:
- Python 3
- Tkinter for GUI
- Pandas for CSV processing

## 🚀 Features

- Upload `.csv` files
- Select SQL dialect (MSSQL / MySQL)
- Auto-detect and filter InventoryCodes
- Live SQL preview window
- Download `.sql` file with one click

## 🧰 Requirements

- Python 3.x
- Libraries:
  - `pandas`
  - `tkinter` (built-in with Python)

Install dependencies if needed:

```bash
pip install pandas
