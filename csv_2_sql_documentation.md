# CSV to SQL Converter GUI - Documentation

## 📦 Project Overview

This application provides a graphical interface to convert inventory data from a CSV file into SQL `INSERT` statements, compatible with either **Microsoft SQL Server (MSSQL)** or **MySQL** syntax. The output can be previewed live and downloaded as a `.sql` file.

Built with:

- Python 3
- Tkinter for GUI
- Pandas for CSV processing

---

## 🚀 Features

- Upload `.csv` files
- Select SQL dialect (MSSQL / MySQL)
- Auto-detect and filter InventoryCodes
- Live SQL preview window
- Download `.sql` file with one click

---

## 🧰 Requirements

- Python 3.x
- Libraries:
  - `pandas`
  - `tkinter` (built-in with Python)

Install dependencies if needed:

```bash
pip install pandas
```

---

## 🖥️ How to Run

### Run with GUI

```bash
python csv_to_sql_gui.py
```

### Build to EXE (Optional)

Requires `pyinstaller`:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --icon=csv2sql_f1.ico csv_to_sql_gui.py
```

The executable will be located in the `dist/` folder.

---

## 🧾 How to Use

1. **Launch App**

   - Double-click the EXE or run the script

2. **Upload CSV**

   - Click **"Upload CSV"** and choose your inventory file (must include `InventoryCode` column)

3. **Select SQL Mode**

   - Choose between **MSSQL** or **MySQL** formatting

4. **Convert to SQL**

   - Click **"Convert to SQL"** to generate SQL statements
   - SQL appears in a live preview panel

5. **Download SQL**

   - Click **"Download SQL File"** to export it as `.sql`

---

## 📄 Notes

- The tool auto-filters for `InventoryCode` values like `22017`, `22018`, `22019`
- SQL formatting uses:
  - `[Column]` for MSSQL
  - \`Column\` for MySQL

---

## 🏷 Example CSV Format

```csv
InventoryCode,Description,Model,Barcode,InventoryType,UOM,IsGST,POSGSTType
22017,"SEJADAH SHIRAZ",,"22017",1,"PCS",1,"Z"
```

---

## 📞 Support

Project developed by **F1TechSpark** For support, contact: [[yourname@example.com](mailto\:yourname@example.com)] or [facebook.com/f1techspark]

