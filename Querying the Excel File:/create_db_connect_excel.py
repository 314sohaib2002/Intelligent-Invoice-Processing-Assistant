import pandas as pd
import sqlite3
import tempfile
import os

def excel_to_sqlite(excel_path: str) -> str:
    """
    Convert Excel file to SQLite database in a temporary location.
    
    Args:
        excel_path: Path to the Excel file
        
    Returns:
        Path to the created SQLite database
    """
    # Read Excel file
    excel_file = "/home/sohaib314/Gsolve/Intelligent_Invoice_Processing_Assistant/Input data/invoice_data.xlsx"
    xls = pd.ExcelFile(excel_file)
    
    # Create database in local folder
    db_path = "invoice_data.db"
    
    # Connect to SQLite
    conn = sqlite3.connect(db_path)
    
    # Convert each sheet to a table
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(excel_file, sheet_name=sheet_name)
        table_name = sheet_name.lower().replace(" ", "_")
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"Created table: {table_name}")
    
    conn.close()
    print(f"\nDatabase created at: {db_path}")
    return db_path

if __name__ == "__main__":
    db_path = excel_to_sqlite("/home/sohaib314/Gsolve/Intelligent_Invoice_Processing_Assistant/Input data/invoice_data.xlsx")
    print(f"Successfully created SQLite database: {db_path}")