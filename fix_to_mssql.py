import re
import os

input_file = "inventory_full_22017_22019.sql"
output_dir = "output"
output_file = os.path.join(output_dir, "inventory_full_22017_22019_mssql.sql")

# Make sure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Load SQL
with open(input_file, "r", encoding="utf-8") as f:
    content = f.read()

# Convert MySQL backticks to MSSQL square brackets
content = re.sub(r"INSERT INTO\s+`(\w+)`", r"INSERT INTO [\1]", content)
content = re.sub(r"`(\w+)`", r"[\1]", content)

# Save MSSQL-compatible version
with open(output_file, "w", encoding="utf-8") as f:
    f.write(content)

print(f"✅ Step 2 done: MSSQL-compatible SQL saved to: {output_file}")
