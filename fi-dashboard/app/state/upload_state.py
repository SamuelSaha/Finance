import reflex as rx
import os
from typing import List
from app.state.base_state import State
from backend.ingestion.linxo_parser import parse_linxo
from backend.ingestion.trade_rep_parser import parse_trade_republic
from backend.ingestion.load_to_duckdb import append_transactions

class UploadState(State):
    """State for the upload page."""
    
    # Selections
    source: str = "linxo" # linxo or trade_republic
    account_id: str = "acc_001" # TODO: Fetch from DB
    
    # Status
    is_uploading: bool = False
    upload_result: str = ""
    
    def set_source(self, value: str):
        """Set the data source."""
        self.source = value
    
    def set_account_id(self, value: str):
        """Set the account ID."""
        self.account_id = value
    
    async def handle_upload(self, files: List[rx.UploadFile]):
        """
        Handle the file upload.
        """
        self.is_uploading = True
        self.upload_result = "Processing..."
        
        # Create a temp directory if it doesn't exist
        upload_dir = "data/staging"
        os.makedirs(upload_dir, exist_ok=True)
        
        for file in files:
            upload_data = await file.read()
            outfile = f"{upload_dir}/{file.filename}"
            
            # Save to disk
            with open(outfile, "wb") as f:
                f.write(upload_data)
                
            # Process based on source
            try:
                if self.source == "linxo":
                    df = parse_linxo(outfile, self.account_id)
                elif self.source == "trade_republic":
                    df = parse_trade_republic(outfile, self.account_id)
                else:
                    self.upload_result = f"Unknown source: {self.source}"
                    self.is_uploading = False
                    return
                
                # Load to DB
                append_transactions(df)
                self.upload_result = f"Successfully ingested {len(df)} transactions from {file.filename}"
                
            except Exception as e:
                self.upload_result = f"Error processing {file.filename}: {str(e)}"
                print(f"Error: {e}")
                
        self.is_uploading = False
