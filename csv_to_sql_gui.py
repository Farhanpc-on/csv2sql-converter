import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import pandas as pd
import os
import re

class CSVtoSQLApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 CSV to SQL Converter")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f0f4f8')
        
        # Modern color scheme
        self.colors = {
            'bg': '#f0f4f8',
            'primary': '#4f46e5',
            'primary_hover': '#4338ca',
            'secondary': '#06b6d4',
            'success': '#10b981',
            'danger': '#ef4444',
            'warning': '#f59e0b',
            'text': '#1f2937',
            'text_light': '#6b7280',
            'card': '#ffffff',
            'border': '#e5e7eb'
        }

        self.sql_mode = tk.StringVar(value="mssql")

        # Main container with padding
        main_container = tk.Frame(root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header Card
        header_card = tk.Frame(main_container, bg=self.colors['card'], relief=tk.RAISED, bd=1)
        header_card.pack(fill=tk.X, pady=(0, 20))
        
        header_frame = tk.Frame(header_card, bg=self.colors['card'])
        header_frame.pack(pady=20)
        
        title_label = tk.Label(header_frame, text="📊 CSV to SQL Converter", 
                               font=("Segoe UI", 24, "bold"), 
                               fg=self.colors['primary'], bg=self.colors['card'])
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame, text="Transform your CSV data into SQL INSERT statements", 
                                 font=("Segoe UI", 11), 
                                 fg=self.colors['text_light'], bg=self.colors['card'])
        subtitle_label.pack(pady=(5, 0))

        # Control Panel Card
        control_card = tk.Frame(main_container, bg=self.colors['card'], relief=tk.RAISED, bd=1)
        control_card.pack(fill=tk.X, pady=(0, 20))
        
        control_frame = tk.Frame(control_card, bg=self.colors['card'])
        control_frame.pack(pady=25, padx=30)

        # File Upload Section
        upload_frame = tk.Frame(control_frame, bg=self.colors['card'])
        upload_frame.pack(fill=tk.X, pady=(0, 20))
        
        upload_label = tk.Label(upload_frame, text="📁 Select CSV File", 
                               font=("Segoe UI", 12, "bold"), 
                               fg=self.colors['text'], bg=self.colors['card'])
        upload_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.upload_btn = tk.Button(upload_frame, text="📂 Browse CSV Files", 
                                   command=self.upload_csv, 
                                   font=("Segoe UI", 11, "bold"),
                                   bg=self.colors['primary'], fg='white',
                                   activebackground=self.colors['primary_hover'],
                                   relief=tk.FLAT, bd=0, padx=20, pady=12,
                                   cursor="hand2")
        self.upload_btn.pack(fill=tk.X)

        # SQL Mode Selection
        mode_frame = tk.Frame(control_frame, bg=self.colors['card'])
        mode_frame.pack(fill=tk.X, pady=(0, 20))
        
        mode_label = tk.Label(mode_frame, text="⚙️ SQL Dialect", 
                              font=("Segoe UI", 12, "bold"), 
                              fg=self.colors['text'], bg=self.colors['card'])
        mode_label.pack(anchor=tk.W, pady=(0, 10))
        
        radio_container = tk.Frame(mode_frame, bg=self.colors['card'])
        radio_container.pack(fill=tk.X)
        
        # Custom styled radio buttons
        self.mssql_radio = tk.Radiobutton(radio_container, text="🔵 Microsoft SQL Server", 
                                         variable=self.sql_mode, value="mssql",
                                         font=("Segoe UI", 11), 
                                         fg=self.colors['text'], bg=self.colors['card'],
                                         selectcolor=self.colors['primary'],
                                         activebackground=self.colors['card'])
        self.mssql_radio.pack(side=tk.LEFT, padx=(0, 30))
        
        self.mysql_radio = tk.Radiobutton(radio_container, text="🟠 MySQL", 
                                         variable=self.sql_mode, value="mysql",
                                         font=("Segoe UI", 11), 
                                         fg=self.colors['text'], bg=self.colors['card'],
                                         selectcolor=self.colors['secondary'],
                                         activebackground=self.colors['card'])
        self.mysql_radio.pack(side=tk.LEFT)

        # Action Buttons
        button_frame = tk.Frame(control_frame, bg=self.colors['card'])
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.convert_btn = tk.Button(button_frame, text="🔄 Convert to SQL", 
                                    command=self.convert_to_sql, state=tk.DISABLED,
                                    font=("Segoe UI", 11, "bold"),
                                    bg=self.colors['success'], fg='white',
                                    activebackground='#059669',
                                    relief=tk.FLAT, bd=0, padx=20, pady=12,
                                    cursor="hand2")
        self.convert_btn.pack(fill=tk.X, pady=(0, 10))

        self.save_btn = tk.Button(button_frame, text="💾 Save SQL File", 
                                 command=self.save_sql_to_file, state=tk.DISABLED,
                                 font=("Segoe UI", 11, "bold"),
                                 bg=self.colors['secondary'], fg='white',
                                 activebackground='#0891b2',
                                 relief=tk.FLAT, bd=0, padx=20, pady=12,
                                 cursor="hand2")
        self.save_btn.pack(fill=tk.X)

        # Output Section Card
        output_card = tk.Frame(main_container, bg=self.colors['card'], relief=tk.RAISED, bd=1)
        output_card.pack(fill=tk.BOTH, expand=True)
        
        output_header = tk.Frame(output_card, bg=self.colors['card'])
        output_header.pack(fill=tk.X, padx=25, pady=(20, 10))
        
        output_label = tk.Label(output_header, text="📝 Generated SQL Output", 
                               font=("Segoe UI", 14, "bold"), 
                               fg=self.colors['text'], bg=self.colors['card'])
        output_label.pack(side=tk.LEFT)
        
        # Copy button
        self.copy_btn = tk.Button(output_header, text="📋 Copy", 
                                 command=self.copy_to_clipboard, state=tk.DISABLED,
                                 font=("Segoe UI", 9),
                                 bg=self.colors['border'], fg=self.colors['text'],
                                 activebackground=self.colors['text_light'],
                                 relief=tk.FLAT, bd=0, padx=10, pady=5,
                                 cursor="hand2")
        self.copy_btn.pack(side=tk.RIGHT)

        # Output Viewer with modern styling
        output_container = tk.Frame(output_card, bg=self.colors['card'])
        output_container.pack(fill=tk.BOTH, expand=True, padx=25, pady=(0, 20))
        
        self.output_text = scrolledtext.ScrolledText(
            output_container, 
            wrap=tk.WORD, 
            font=("Consolas", 10), 
            height=15,
            bg='#f8fafc', 
            fg=self.colors['text'],
            insertbackground=self.colors['primary'],
            selectbackground=self.colors['primary'],
            selectforeground='white',
            relief=tk.FLAT,
            bd=1,
            padx=15,
            pady=15
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)

        # Status bar
        self.status_frame = tk.Frame(main_container, bg=self.colors['card'], relief=tk.RAISED, bd=1)
        self.status_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.status_label = tk.Label(self.status_frame, text="✨ Ready to convert your CSV files", 
                                    font=("Segoe UI", 9), 
                                    fg=self.colors['text_light'], bg=self.colors['card'])
        self.status_label.pack(pady=8)

        self.csv_path = None
        self.output_sql = ""

    def upload_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if path:
            self.csv_path = path
            self.convert_btn.config(state=tk.NORMAL)
            self.status_label.config(text=f"✅ Loaded: {os.path.basename(path)}")
            messagebox.showinfo("CSV Uploaded", f"Successfully loaded:\n{os.path.basename(path)}")

    def copy_to_clipboard(self):
        if self.output_sql:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.output_sql)
            self.status_label.config(text="📋 SQL copied to clipboard!")
            messagebox.showinfo("Copied", "SQL has been copied to clipboard!")

    def convert_to_sql(self):
        try:
            self.status_label.config(text="🔄 Processing CSV file...")
            self.root.update()
            
            df = pd.read_csv(self.csv_path)

            # Validation: Ensure required column exists
            if 'InventoryCode' not in df.columns:
                messagebox.showerror("Validation Error", "CSV must include an 'InventoryCode' column.")
                self.status_label.config(text="❌ Validation failed: Missing InventoryCode column")
                return

            # Ask which InventoryCodes to include (optional prompt)
            all_codes = df['InventoryCode'].dropna().unique().tolist()
            if len(all_codes) > 10:
                selected_codes = [22017, 22018, 22019]  # Hardcoded fallback
            else:
                selected_codes = all_codes

            df = df[df['InventoryCode'].isin(selected_codes)]
            full_column_list = list(df.columns)

            self.status_label.config(text="⚙️ Generating SQL statements...")
            self.root.update()

            sql_statements = []
            for _, row in df.iterrows():
                values = []
                for col in full_column_list:
                    val = row.get(col, None)
                    if pd.isna(val) or col not in row:
                        values.append("NULL")
                    elif isinstance(val, (int, float)) and not isinstance(val, bool):
                        values.append(str(val))
                    elif isinstance(val, bool):
                        values.append("1" if val else "0")
                    else:
                        safe_val = str(val).replace("'", "''")
                        values.append(f"'{safe_val}'")

                if self.sql_mode.get() == "mssql":
                    columns = ', '.join(f'[{col}]' for col in full_column_list)
                    table = "[tblInventory]"
                else:
                    columns = ', '.join(f'`{col}`' for col in full_column_list)
                    table = "`tblInventory`"

                vals = ', '.join(values)
                sql = f"INSERT INTO {table} ({columns}) VALUES ({vals});"
                sql_statements.append(sql)

            self.output_sql = "\n".join(sql_statements)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, self.output_sql)
            self.save_btn.config(state=tk.NORMAL)
            self.copy_btn.config(state=tk.NORMAL)
            
            total_records = len(sql_statements)
            self.status_label.config(text=f"✅ Generated {total_records} SQL statements successfully!")
            messagebox.showinfo("Success", f"SQL generated successfully!\n\nTotal records: {total_records}\nDialect: {self.sql_mode.get().upper()}")

        except Exception as e:
            self.status_label.config(text="❌ Error occurred during conversion")
            messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")

    def save_sql_to_file(self):
        try:
            filetypes = [("SQL File", "*.sql")]
            path = filedialog.asksaveasfilename(
                defaultextension=".sql", 
                filetypes=filetypes,
                title="Save SQL File"
            )
            if path:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(self.output_sql)
                self.status_label.config(text=f"💾 SQL saved to: {os.path.basename(path)}")
                messagebox.showinfo("Saved", f"SQL saved to:\n{os.path.basename(path)}")
        except Exception as e:
            self.status_label.config(text="❌ Failed to save file")
            messagebox.showerror("Save Error", f"Failed to save file:\n{str(e)}")

if __name__ == '__main__':
    root = tk.Tk()
    app = CSVtoSQLApp(root)
    root.mainloop()
