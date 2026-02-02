@echo off
cls
echo ================================
echo  CSV to MSSQL SQL Converter
echo ================================

:: Step 1 - Generate MySQL-style SQL
echo.
echo [1/2] Generating SQL insert file from inv.csv...
python generate_insert_sql.py

:: Step 2 - Fix to MSSQL format
echo.
echo [2/2] Converting to MSSQL-compatible format...
python fix_to_mssql.py

echo.
echo ✅ All done! Output saved to: output\inventory_full_22017_22019_mssql.sql
pause
