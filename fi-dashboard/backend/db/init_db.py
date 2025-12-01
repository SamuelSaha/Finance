import duckdb
from pathlib import Path
import sys

# Add project root to path so we can import backend
project_root = Path(__file__).resolve().parents[2]
sys.path.append(str(project_root))

from backend.db.duckdb_client import get_db_connection

def init_db():
    print("Initializing database...")
    conn = get_db_connection()
    
    schema_path = Path(__file__).parent / "schema.sql"
    with open(schema_path, "r") as f:
        schema_sql = f.read()
        
    conn.execute(schema_sql)
    print("Database initialized successfully.")
    conn.close()

if __name__ == "__main__":
    init_db()
