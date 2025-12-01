from datetime import date
from typing import List, Dict, Any
from pydantic import BaseModel
from backend.db.duckdb_client import get_db_connection

class AnalyticsMetrics(BaseModel):
    personal_inflation: float
    impulse_spend_index: float
    recurring_ratio: float
    top_merchants: List[Dict[str, Any]]
    category_breakdown: List[Dict[str, Any]]

def compute_analytics_metrics(start_date: date, end_date: date) -> AnalyticsMetrics:
    conn = get_db_connection(read_only=True)
    
    # 1. Personal Inflation (Avg monthly expense this year vs last year)
    # Simplified: just compare avg expense in current range vs same range last year
    # For now, let's just return 0 as placeholder or simple calc
    personal_inflation = 0.0 # Placeholder
    
    # 2. Impulse Spend Index (Unplanned Wants / Total Spend)
    impulse_query = """
    SELECT 
        SUM(CASE WHEN is_planned = FALSE AND category_group = 'Wants' THEN ABS(amount) ELSE 0 END),
        SUM(CASE WHEN category_type IN ('expense', 'tax', 'fee') THEN ABS(amount) ELSE 0 END)
    FROM transactions
    WHERE tx_date BETWEEN ? AND ?
    """
    imp_res = conn.execute(impulse_query, [start_date, end_date]).fetchone()
    unplanned_wants = imp_res[0] or 0.0
    total_spend = imp_res[1] or 0.0
    impulse_spend_index = unplanned_wants / total_spend if total_spend > 0 else 0.0
    
    # 3. Recurring Ratio
    rec_query = """
    SELECT 
        SUM(CASE WHEN is_recurring THEN ABS(amount) ELSE 0 END),
        SUM(CASE WHEN category_type IN ('expense', 'tax', 'fee') THEN ABS(amount) ELSE 0 END)
    FROM transactions
    WHERE tx_date BETWEEN ? AND ?
    """
    rec_res = conn.execute(rec_query, [start_date, end_date]).fetchone()
    recurring_spend = rec_res[0] or 0.0
    total_spend_rec = rec_res[1] or 0.0
    recurring_ratio = recurring_spend / total_spend_rec if total_spend_rec > 0 else 0.0
    
    # 4. Top Merchants
    top_merch_query = """
    SELECT merchant, SUM(ABS(amount)) as spend
    FROM transactions
    WHERE tx_date BETWEEN ? AND ? 
      AND category_type = 'expense'
      AND merchant IS NOT NULL
    GROUP BY 1
    ORDER BY 2 DESC
    LIMIT 5
    """
    top_merch_res = conn.execute(top_merch_query, [start_date, end_date]).fetchall()
    top_merchants = [{"merchant": r[0], "amount": r[1]} for r in top_merch_res]
    
    # 5. Category Breakdown
    cat_query = """
    SELECT category_group, SUM(ABS(amount))
    FROM transactions
    WHERE tx_date BETWEEN ? AND ?
      AND category_type = 'expense'
    GROUP BY 1
    ORDER BY 2 DESC
    """
    cat_res = conn.execute(cat_query, [start_date, end_date]).fetchall()
    category_breakdown = [{"category": r[0], "amount": r[1]} for r in cat_res]
    
    conn.close()
    
    return AnalyticsMetrics(
        personal_inflation=personal_inflation,
        impulse_spend_index=impulse_spend_index,
        recurring_ratio=recurring_ratio,
        top_merchants=top_merchants,
        category_breakdown=category_breakdown
    )
