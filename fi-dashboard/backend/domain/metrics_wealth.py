from datetime import date
from typing import List, Dict, Any
from pydantic import BaseModel
from backend.db.duckdb_client import get_db_connection

class WealthMetrics(BaseModel):
    asset_allocation: List[Dict[str, Any]]
    currency_exposure: List[Dict[str, Any]]
    real_roi: float # Placeholder
    cash_buffer_months: float

def compute_wealth_metrics() -> WealthMetrics:
    conn = get_db_connection(read_only=True)
    
    # 1. Asset Allocation (by Asset Class)
    # From holdings + accounts
    # Accounts map to 'Cash' usually, unless specified
    # Holdings have asset_class
    
    # Union accounts and holdings
    alloc_query = """
    WITH assets AS (
        SELECT 
            'Cash' as asset_class,
            SUM(amount) as value
        FROM transactions t
        JOIN accounts a ON t.account_id = a.account_id
        WHERE a.account_type IN ('checking', 'savings', 'wallet')
        GROUP BY 1
        
        UNION ALL
        
        SELECT 
            asset_class,
            SUM(quantity * cost_basis / quantity) as value -- Approximation using cost basis if price missing
            -- In real app, join with prices table
        FROM holdings
        GROUP BY 1
    )
    SELECT asset_class, SUM(value) FROM assets GROUP BY 1
    """
    # Note: The above query is very approximate. 
    # Better: Use latest prices for holdings.
    # For now, let's assume we just query what we have.
    # Since we don't have holdings populated yet, this might return just Cash.
    
    # Fallback to just accounts for now
    alloc_query_simple = """
    SELECT 
        CASE 
            WHEN a.account_type IN ('checking', 'savings') THEN 'Cash'
            WHEN a.account_type IN ('PEA', 'CTO') THEN 'Equity' -- Simplification
            ELSE 'Other'
        END as asset_class,
        SUM(t.amount) as value
    FROM transactions t
    JOIN accounts a ON t.account_id = a.account_id
    GROUP BY 1
    """
    alloc_res = conn.execute(alloc_query_simple).fetchall()
    asset_allocation = [{"asset": r[0], "value": r[1]} for r in alloc_res]
    
    # 2. Currency Exposure
    curr_query = """
    SELECT currency, SUM(amount) 
    FROM transactions 
    GROUP BY 1
    """
    curr_res = conn.execute(curr_query).fetchall()
    currency_exposure = [{"currency": r[0], "value": r[1]} for r in curr_res]
    
    # 3. Cash Buffer
    # Liquid cash / Avg monthly expense (calculated in executive, but let's re-estimate or pass it)
    # For standalone, we re-calc
    cash_buffer_months = 0.0 # Placeholder
    
    conn.close()
    
    return WealthMetrics(
        asset_allocation=asset_allocation,
        currency_exposure=currency_exposure,
        real_roi=0.0,
        cash_buffer_months=cash_buffer_months
    )
