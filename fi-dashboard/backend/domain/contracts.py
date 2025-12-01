from enum import Enum
from typing import Optional, List, Dict, Any
from pydantic import BaseModel

# --- ENUMS ---

class TimeRangePreset(str, Enum):
    LAST_30_DAYS = "1M"
    LAST_3_MONTHS = "3M"
    LAST_6_MONTHS = "6M"
    LAST_YEAR = "1Y"
    YTD = "YTD"
    ALL_TIME = "All"
    # Debt specific
    ONE_YEAR = "1 Year"
    FIVE_YEARS = "5 Years"
    FULL_TERM = "Full Term"

class TimeGranularity(str, Enum):
    DAY = "day"
    WEEK = "week"
    MONTH = "month"

class DebtStrategy(str, Enum):
    MINIMUM_PAYMENT = "MINIMUM_PAYMENT"
    SNOWBALL = "SNOWBALL"
    AVALANCHE = "AVALANCHE"
    CUSTOM = "CUSTOM"

class ForecastMethod(str, Enum):
    LINEAR = "LINEAR"
    MOVING_AVERAGE = "MOVING_AVERAGE"
    ARIMA = "ARIMA"
    MANUAL = "MANUAL"

class CreditScoreModel(str, Enum):
    FICO_8 = "FICO Score 8"
    VANTAGE_3 = "VantageScore 3.0"

class LiabilityType(str, Enum):
    CREDIT_CARD = "Credit Card"
    MORTGAGE = "Mortgage"
    AUTO_LOAN = "Auto Loan"
    STUDENT_LOAN = "Student Loan"
    PERSONAL_LOAN = "Personal Loan"
    OTHER = "Other"

class GoalStatus(str, Enum):
    ON_TRACK = "On Track"
    BEHIND = "Behind"
    AT_RISK = "At Risk"
    NOT_STARTED = "Not Started"
    COMPLETED = "Completed"

# --- DATA CONTRACTS (SCHEMAS) ---

class StrategyMetadata(BaseModel):
    id: DebtStrategy
    display_name: str
    description: str

class TimeRangeConfig(BaseModel):
    preset: TimeRangePreset
    explicit_start: Optional[str] = None
    explicit_end: Optional[str] = None
    granularity: TimeGranularity

class ForecastSettings(BaseModel):
    enabled: bool
    method: ForecastMethod
    horizon_months: int
    confidence: float # 0-1

class Liability(BaseModel):
    id: str
    name: str
    type: LiabilityType
    balance: float
    apr: float
    min_payment: float
    due_date: str
    currency: str = "USD"

class CreditScore(BaseModel):
    score: int
    model: CreditScoreModel
    status: str # Excellent, Good, etc.
    updated_at: str

class CashFlowSeries(BaseModel):
    date: str
    income: float
    expenses: float
    net_flow: float
    is_forecast: bool = False

class PortfolioSeries(BaseModel):
    date: str
    net_deposits: float
    market_gains: float
    total_value: float

class Holding(BaseModel):
    asset_id: str
    ticker: Optional[str]
    name: str
    quantity: float
    price: float
    value: float
    daily_pnl: float
    daily_pnl_pct: float
    cost_basis: float
    currency: str = "USD"

class Goal(BaseModel):
    id: str
    name: str
    target_amount: float
    current_amount: float
    deadline: str
    monthly_contribution: float
    status: GoalStatus
