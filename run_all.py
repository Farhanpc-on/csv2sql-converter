import subprocess

print("=== CSV to MSSQL SQL Converter ===")

print("\n[1/2] Running generate_insert_sql.py...")
subprocess.run(["python", "generate_insert_sql.py"], check=True)

print("\n[2/2] Running fix_to_mssql.py...")
subprocess.run(["python", "fix_to_mssql.py"], check=True)

print("\n✅ All done! Check output folder.")
input("Press Enter to exit...")
