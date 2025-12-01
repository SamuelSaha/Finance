from datetime import date
from typing import Optional, List
from pydantic import BaseModel, Field

class Account(BaseModel):
    account_id: str
    institution: str
    account_name: str
    account_type: str
    currency: str = "EUR"
    tax_wrapper: Optional[str] = None
    is_credit: bool = False
    credit_limit: Optional[float] = None
    opened_on: Optional[date] = None
    closed_on: Optional[date] = None

class Transaction(BaseModel):
    tx_id: str
    source: str
    account_id: str
    tx_date: date
    booking_date: Optional[date] = None
    description: str
    merchant: Optional[str] = None
    amount: float
    currency: str = "EUR"
    category_raw: Optional[str] = None
    category_group: Optional[str] = None
    category_type: Optional[str] = None
    is_planned: bool = False
    is_recurring: bool = False
    is_fx: bool = False
    fx_optimal: bool = False
    is_tax: bool = False
    is_fee: bool = False
    is_passive_income: bool = False
    tags: List[str] = Field(default_factory=list)

class Holding(BaseModel):
    holding_id: str
    account_id: str
    symbol: str
    name: str
    asset_class: str
    region: Optional[str] = None
    currency: str = "EUR"
    quantity: float
    cost_basis: float
