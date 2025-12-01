import polars as pl
import hashlib
from datetime import date
from typing import Optional

def generate_tx_id(source: str, date_str: str, amount: float, desc: str, account_id: str) -> str:
    unique_str = f"{source}{date_str}{amount}{desc}{account_id}"
    return hashlib.md5(unique_str.encode()).hexdigest()

def parse_trade_republic(file_path: str, account_id: str) -> pl.DataFrame:
    """
    Parses a Trade Republic export CSV.
    """
    df = pl.read_csv(file_path, separator=",") # TR usually uses comma
    
    # TR Columns: Date, Type, Value, Amount, Currency, ...
    # Map to schema
    
    # Rename
    df = df.rename({
        "Date": "tx_date",
        "Type": "description", # Use Type as description for now
        "Amount": "amount",
        # "Value": "amount" # Sometimes it's Value
    }, strict=False)
    
    # Date parsing
    df = df.with_columns(
        pl.col("tx_date").str.strptime(pl.Date, format="%Y-%m-%d", strict=False)
    )
    
    # Add metadata
    df = df.with_columns([
        pl.lit("trade_republic").alias("source"),
        pl.lit(account_id).alias("account_id"),
        pl.lit("EUR").alias("currency"),
        pl.lit("Investment").alias("category_raw")
    ])
    
    def enrich_row(row):
        tx_id = generate_tx_id("trade_republic", str(row["tx_date"]), row["amount"], row["description"], account_id)
        
        desc = row["description"].lower()
        amount = row["amount"]
        
        cat_group = "Growth"
        cat_type = "investment"
        is_passive = False
        is_fee = False
        
        if "dividend" in desc:
            cat_group = "Growth"
            cat_type = "income"
            is_passive = True
        elif "interest" in desc:
            cat_group = "Growth"
            cat_type = "income"
            is_passive = True
        elif "deposit" in desc:
            cat_group = "Transfer"
            cat_type = "transfer"
        elif "withdrawal" in desc:
            cat_group = "Transfer"
            cat_type = "transfer"
        elif amount < 0 and "buy" not in desc: # Fee?
             # Heuristic
             pass
             
        return {
            "tx_id": tx_id,
            "category_group": cat_group,
            "category_type": cat_type,
            "is_planned": False,
            "is_recurring": False,
            "is_fx": False,
            "fx_optimal": False,
            "is_tax": False, # TR handles tax separately usually
            "is_fee": is_fee,
            "is_passive_income": is_passive
        }

    enriched = df.select(
        pl.struct(["tx_date", "amount", "description"]).map_elements(enrich_row, return_dtype=pl.Struct({
            "tx_id": pl.String,
            "category_group": pl.String,
            "category_type": pl.String,
            "is_planned": pl.Boolean,
            "is_recurring": pl.Boolean,
            "is_fx": pl.Boolean,
            "fx_optimal": pl.Boolean,
            "is_tax": pl.Boolean,
            "is_fee": pl.Boolean,
            "is_passive_income": pl.Boolean
        })).alias("enriched")
    )
    
    df = df.hstack(enriched.unnest("enriched"))
    
    return df
