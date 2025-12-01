import duckdb
import os
from pathlib import Path

# Define the database path relative to the project root
# Assuming this code runs from within the app or scripts, we need a reliable way to find the data dir.
# For now, we'll use an environment variable or default to a relative path.

DB_PATH = os.getenv("LOCAL_DB_PATH", "data/fi.duckdb")

def get_db_connection(read_only=False):
    """
    Returns a DuckDB connection.
    Ensure the directory exists before connecting.
    """
    # If DB_PATH is relative, make it relative to the cwd (which should be project root)
    # or handle it more robustly.
    db_file = Path(DB_PATH).resolve()
    db_file.parent.mkdir(parents=True, exist_ok=True)
    
    conn = duckdb.connect(str(db_file), read_only=read_only)
    return conn

def execute_query(query: str, params=None, read_only=False):
    """
    Executes a query and returns the result.
    """
    conn = get_db_connection(read_only=read_only)
    try:
        if params:
            return conn.execute(query, params).fetchall()
        else:
            return conn.execute(query).fetchall()
    finally:
        conn.close()
