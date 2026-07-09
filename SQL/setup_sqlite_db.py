import os
import sqlite3
# pyrefly: ignore [missing-import]
import pandas as pd

def setup_database():
    db_path = os.path.join("SQL", "hr_analytics.db")
    csv_path = os.path.join("Dataset", "hr_employee_attrition_clean.csv")
    schema_path = os.path.join("SQL", "create_schema.sql")
    queries_path = os.path.join("SQL", "hr_queries.sql")
    
    print("--- Starting SQLite Database Setup ---")
    
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Cleaned CSV data not found at: {csv_path}. Please run Python/data_cleaning.py first.")
    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"SQL Schema file not found at: {schema_path}")
    if not os.path.exists(queries_path):
        raise FileNotFoundError(f"SQL Queries file not found at: {queries_path}")
        
    # Read the clean dataset
    df = pd.read_csv(csv_path)
    
    # Connect to SQLite (creates the db file if it doesn't exist)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # In SQLite, CREATE DATABASE is not needed or supported. We'll strip it from the schema.
    with open(schema_path, 'r') as f:
        schema_sql = f.read()
        
    # Standardize the schema for SQLite: remove MySQL-specific CREATE DATABASE / USE commands
    sqlite_schema_statements = []
    current_statement = []
    for line in schema_sql.splitlines():
        line_clean = line.strip()
        if not line_clean or line_clean.startswith("--"):
            continue
        if "CREATE DATABASE" in line_clean or "USE " in line_clean:
            continue
        current_statement.append(line)
        if line_clean.endswith(";"):
            sqlite_schema_statements.append(" ".join(current_statement))
            current_statement = []
            
    # Run the schema statements to create the table
    print("Creating tables...")
    for stmt in sqlite_schema_statements:
        cursor.execute(stmt)
    conn.commit()
    
    # Import the Pandas DataFrame into SQLite
    print("Importing cleaned CSV data into 'employees' table...")
    df.to_sql("employees", conn, if_exists="append", index=False)
    conn.commit()
    print("Data imported successfully.")
    
    # Read and split SQL queries
    with open(queries_path, 'r') as f:
        queries_sql = f.read()
        
    # Execute and display queries
    print("\n--- Executing SQL Analysis Queries ---")
    query_sections = queries_sql.split(";")
    for section in query_sections:
        section = section.strip()
        if not section:
            continue
            
        # Extract the title/comment for output formatting
        title = "SQL Query"
        lines = section.splitlines()
        for line in lines:
            if line.strip().startswith("--"):
                title = line.replace("--", "").strip()
                break
                
        # Clean query
        query_lines = [l for l in lines if not l.strip().startswith("--")]
        query = " ".join(query_lines).strip()
        if not query:
            continue
            
        print(f"\n>> Query: {title}")
        try:
            # We can use pandas to read and display SQL results as a neat dataframe table
            result_df = pd.read_sql_query(query, conn)
            print(result_df.to_string(index=False))
        except Exception as e:
            print(f"Error running query: {e}")
            
    conn.close()
    print("\n--- SQLite Database Setup & Analysis Complete ---")

if __name__ == "__main__":
    setup_database()
