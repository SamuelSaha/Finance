import polars as pl
import hashlib
from datetime import date
from typing import Optional
from backend.ingestion.category_mapping import map_category

def generate_tx_id(source: str, date_str: str, amount: float, desc: str, account_id: str) -> str:
    unique_str = f"{source}{date_str}{amount}{desc}{account_id}"
    return hashlib.md5(unique_str.encode()).hexdigest()

def parse_linxo(file_path: str, account_id: str) -> pl.DataFrame:
    """
    Parses a Linxo export file (CSV/TSV) into a normalized Polars DataFrame.
    """
    # Detect separator (Linxo often uses ;)
    try:
        df = pl.read_csv(file_path, separator=";")
    except:
        df = pl.read_csv(file_path, separator=",")
        
    # Rename columns to standard names (adjust based on actual Linxo header)
    # Example Linxo headers: Date, Libellé, Montant, Catégorie, Notes
    # We need to map them to: tx_date, description, amount, category_raw
    
    # Normalize column names
    df = df.rename({
        "Date": "tx_date",
        "Libellé": "description",
        "Montant": "amount",
        "Catégorie": "category_raw",
        "Notes": "notes" # Optional
    }, strict=False) # strict=False to ignore if some cols missing
    
    # Convert date
    df = df.with_columns(
        pl.col("tx_date").str.strptime(pl.Date, format="%d/%m/%Y", strict=False) # Adjust format as needed
    )
    
    # Convert amount (handle comma as decimal if needed)
    # If amount is string with comma
    if df["amount"].dtype == pl.String:
        df = df.with_columns(
            pl.col("amount").str.replace(",", ".").cast(pl.Float64)
        )
        
    # Add metadata columns
    df = df.with_columns([
        pl.lit("linxo").alias("source"),
        pl.lit(account_id).alias("account_id"),
        pl.lit("EUR").alias("currency")
    ])
    
    # Generate tx_id
    # We need to do this row-wise or using struct
    # For performance in Polars, we can use struct and apply
    # But for simplicity in this initial version, we might iterate or use a UDF
    
    # Let's use map_elements (apply) for ID generation and category mapping
    # Note: This is slower than native polars exprs but easiest for complex logic
    
    def enrich_row(row):
        tx_id = generate_tx_id("linxo", str(row["tx_date"]), row["amount"], row["description"], account_id)
        cat_group, cat_type = map_category(row["category_raw"], row["description"], row["amount"])
        
        return {
            "tx_id": tx_id,
            "category_group": cat_group,
            "category_type": cat_type,
            "is_planned": False,
            "is_recurring": False, # TODO: Implement detection
            "is_fx": False,
            "fx_optimal": False,
            "is_tax": cat_type == "tax",
            "is_fee": cat_type == "fee",
            "is_passive_income": False # TODO: Check rules
        }

    # Apply enrichment
    # This returns a struct column
    enriched = df.select(
        pl.struct(["tx_date", "amount", "description", "category_raw"]).map_elements(enrich_row, return_dtype=pl.Struct({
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
    
    # Unpack struct
    df = df.hstack(enriched.unnest("enriched"))
    
    return df
