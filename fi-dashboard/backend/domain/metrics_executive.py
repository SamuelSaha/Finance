from datetime import date, timedelta
from typing import List, Dict, Any
from pydantic import BaseModel
import duckdb
from backend.db.duckdb_client import get_db_connection

class ExecutiveMetrics(BaseModel):
    # Core metrics
    net_worth: float
    liquidity_ratio: float
    savings_rate: float
    runway_months: float
    fi_ratio: float
    effective_tax_rate: float
    fee_drag: float
    credit_utilization: float
    
    # Precomputed percentages for UI gauges (0-100)
    liquidity_percentage: int = 0
    fi_percentage: int = 0
    tax_percentage: int = 0
    savings_percentage: int = 0
    credit_percentage: int = 0
    
    # Time series
    net_worth_series: List[Dict[str, Any]] = []
    cashflow_series: List[Dict[str, Any]] = []

def compute_executive_metrics(start_date: date = None, end_date: date = None) -> ExecutiveMetrics:
    """
    Computes high-level executive metrics from DuckDB.
    """
    conn = get_db_connection(read_only=True)
    
    if not start_date:
        start_date = date.today().replace(day=1) - timedelta(days=365)
    if not end_date:
        end_date = date.today()

    nw_query = """
    WITH account_balances AS (
        SELECT 
            account_id, 
            SUM(amount) as balance 
        FROM transactions 
        GROUP BY account_id
    )
    SELECT SUM(balance) FROM account_balances
    """
    net_worth = conn.execute(nw_query).fetchone()[0] or 0.0
    
    cf_query = """
    SELECT 
        SUM(CASE WHEN category_type = 'income' THEN amount ELSE 0 END) as total_income,
        SUM(CASE WHEN category_type IN ('expense', 'tax', 'fee') THEN ABS(amount) ELSE 0 END) as total_expenses,
        SUM(CASE WHEN is_passive_income THEN amount ELSE 0 END) as passive_income,
        SUM(CASE WHEN is_tax THEN ABS(amount) ELSE 0 END) as total_taxes,
        SUM(CASE WHEN is_fee THEN ABS(amount) ELSE 0 END) as total_fees
    FROM transactions
    WHERE tx_date BETWEEN ? AND ?
    """
    cf_res = conn.execute(cf_query, [start_date, end_date]).fetchone()
    total_income = cf_res[0] or 0.0
    total_expenses = cf_res[1] or 0.0
    passive_income = cf_res[2] or 0.0
    total_taxes = cf_res[3] or 0.0
    total_fees = cf_res[4] or 0.0
    
    savings_rate = (total_income - total_expenses) / total_income if total_income > 0 else 0.0
    
    liq_query = """
    SELECT SUM(t.amount) 
    FROM transactions t
    JOIN accounts a ON t.account_id = a.account_id
    WHERE a.account_type IN ('checking', 'savings')
    """
    liquid_assets = conn.execute(liq_query).fetchone()[0] or 0.0
    
    monthly_expenses = total_expenses / 12
    if (end_date - start_date).days < 30:
        monthly_expenses = total_expenses
    elif (end_date - start_date).days > 0:
         monthly_expenses = total_expenses / ((end_date - start_date).days / 30)
         
    liquidity_ratio = liquid_assets / monthly_expenses if monthly_expenses > 0 else 0.0
    runway_months = liquidity_ratio
    
    fi_ratio = passive_income / monthly_expenses if monthly_expenses > 0 else 0.0
    effective_tax_rate = total_taxes / total_income if total_income > 0 else 0.0
    fee_drag = total_fees / net_worth if net_worth > 0 else 0.0
    
    cu_query = """
    WITH credit_bals AS (
        SELECT 
            t.account_id, 
            SUM(t.amount) as balance,
            MAX(a.credit_limit) as limit
        FROM transactions t
        JOIN accounts a ON t.account_id = a.account_id
        WHERE a.is_credit = TRUE
        GROUP BY t.account_id
    )
    SELECT SUM(ABS(balance)), SUM(limit) FROM credit_bals WHERE balance < 0
    """
    cu_res = conn.execute(cu_query).fetchone()
    used_credit = cu_res[0] or 0.0
    total_limit = cu_res[1] or 0.0
    credit_utilization = used_credit / total_limit if total_limit > 0 else 0.0
    
    nw_series_query = """
    WITH monthly_tx AS (
        SELECT 
            strftime(tx_date, '%Y-%m') as month,
            SUM(amount) as net_change
        FROM transactions
        WHERE tx_date <= ?
        GROUP BY 1
    ),
    cumulative AS (
        SELECT 
            month, 
            SUM(net_change) OVER (ORDER BY month) as value
        FROM monthly_tx
    )
    SELECT month, value FROM cumulative
    ORDER BY month
    """
    nw_series_res = conn.execute(nw_series_query, [end_date]).fetchall()
    net_worth_series = [{"date": r[0], "value": r[1]} for r in nw_series_res]
    
    cf_series_query = """
    SELECT 
        strftime(tx_date, '%Y-%m') as month,
        SUM(CASE WHEN category_type = 'income' THEN amount ELSE 0 END) as income,
        SUM(CASE WHEN category_type IN ('expense', 'tax', 'fee') THEN ABS(amount) ELSE 0 END) as expenses,
        SUM(amount) as savings
    FROM transactions
    WHERE tx_date BETWEEN ? AND ?
    GROUP BY 1
    ORDER BY 1
    """
    cf_series_res = conn.execute(cf_series_query, [start_date, end_date]).fetchall()
    cashflow_series = [
        {"date": r[0], "income": r[1], "expenses": r[2], "savings": r[3]} 
        for r in cf_series_res
    ]
    
    conn.close()
    
    # Compute percentages for gauges (as integers)
    liquidity_percentage = int(min(100, (liquidity_ratio / 12) * 100)) if liquidity_ratio > 0 else 0
    fi_percentage = int(min(100, fi_ratio * 100))
    tax_percentage = int(effective_tax_rate * 100)
    savings_percentage = int(savings_rate * 100)
    credit_percentage = int(credit_utilization * 100)
    
    return ExecutiveMetrics(
        net_worth=net_worth,
        liquidity_ratio=liquidity_ratio,
        savings_rate=savings_rate,
        runway_months=runway_months,
        fi_ratio=fi_ratio,
        effective_tax_rate=effective_tax_rate,
        fee_drag=fee_drag,
        credit_utilization=credit_utilization,
        liquidity_percentage=liquidity_percentage,
        fi_percentage=fi_percentage,
        tax_percentage=tax_percentage,
        savings_percentage=savings_percentage,
        credit_percentage=credit_percentage,
        net_worth_series=net_worth_series,
        cashflow_series=cashflow_series
    )
