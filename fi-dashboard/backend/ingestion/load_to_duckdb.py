import duckdb
import polars as pl
from backend.db.duckdb_client import get_db_connection

def append_transactions(df: pl.DataFrame):
    """
    Appends transactions to the DuckDB table, handling duplicates via upsert or ignore.
    """
    conn = get_db_connection()
    
    # Register the Polars DF as a view in DuckDB
    conn.register("df_view", df)
    
    # Insert new records (ignore duplicates based on tx_id)
    # DuckDB supports INSERT OR IGNORE or upsert logic
    
    query = """
    INSERT INTO transactions 
    SELECT 
        tx_id, source, account_id, tx_date, NULL as booking_date, 
        description, NULL as merchant, amount, currency, 
        category_raw, category_group, category_type, 
        is_planned, is_recurring, is_fx, fx_optimal, 
        is_tax, is_fee, is_passive_income, NULL as tags
    FROM df_view
    WHERE tx_id NOT IN (SELECT tx_id FROM transactions)
    """
    
    conn.execute(query)
    print(f"Inserted rows into transactions.")
    
    conn.unregister("df_view")
    conn.close()
