"""
Finance State - Comprehensive calculations for all dashboard metrics
Implements all formulas and logic from the detailed specification
"""

import reflex as rx
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import statistics


class FinanceState(rx.State):
    """
    Centralized state for finance dashboard
    Implements all calculations per specification
    """
    
    # ========== RAW DATA ==========
    # These would be loaded from database
    net_worth_today: float = 45234.0
    net_worth_30d_ago: float = 43084.0
    net_worth_1y_ago: float = 38500.0
    
    cash_accounts_balance: float = 12450.0
    avg_monthly_expenses_3m: float = 2975.0
    essential_monthly_expenses: float = 2950.0
    emergency_fund_target_months: float = 6.0
    
    month_income_total: float = 4250.0
    month_expenses_total: float = 2975.0
    
    total_card_balance: float = 1350.0
    total_card_limit: float = 7500.0
    
    # Investment data
    total_investments: float = 28450.0
    total_contributions: float = 25120.0
    investments_1d_change: float = 325.0
    
    # Debt data
    debts: List[Dict] = [
        {
            "name": "Chase Freedom",
            "type": "Credit Card",
            "balance": 1350.0,
            "apr": 18.5,
            "min_payment": 45.0,
            "limit": 5000.0
        },
        {
            "name": "Student Loan A",
            "type": "Student Loan",
            "balance": 12500.0,
            "apr": 4.5,
            "min_payment": 125.0,
            "limit": None
        },
        {
            "name": "Car Loan",
            "type": "Auto Loan",
            "balance": 8450.0,
            "apr": 3.9,
            "min_payment": 285.0,
            "limit": None
        },
    ]
    
    # Goals data
    goals: List[Dict] = [
        {
            "name": "Emergency Fund",
            "type": "Savings",
            "target_amount": 17700.0,
            "current_amount": 12450.0,
            "target_date": "2025-12-31",
            "priority": "High"
        },
        {
            "name": "House Down Payment",
            "type": "Savings",
            "target_amount": 50000.0,
            "current_amount": 15000.0,
            "target_date": "2027-06-30",
            "priority": "High"
        },
        {
            "name": "Japan Trip 2025",
            "type": "Travel",
            "target_amount": 5000.0,
            "current_amount": 3200.0,
            "target_date": "2025-09-01",
            "priority": "Medium"
        },
    ]
    
    # Category spending data
    category_spending: Dict[str, float] = {
        "Housing": 1200.0,
        "Food & Groceries": 450.0,
        "Dining/Entertainment": 375.0,
        "Transport": 450.0,
        "Utilities": 180.0,
        "Insurance": 220.0,
        "Other": 100.0,
    }
    
    category_budgets: Dict[str, float] = {
        "Housing": 1250.0,
        "Food & Groceries": 500.0,
        "Dining/Entertainment": 400.0,
        "Transport": 500.0,
        "Utilities": 200.0,
        "Insurance": 220.0,
        "Other": 150.0,
    }
    
    # ========== COMPUTED PROPERTIES ==========
    
    @rx.var
    def net_worth_delta_amount(self) -> float:
        """Calculate net worth change vs last month"""
        return self.net_worth_today - self.net_worth_30d_ago
    
    @rx.var
    def net_worth_delta_pct(self) -> float:
        """Calculate net worth change percentage"""
        if self.net_worth_30d_ago == 0:
            return 0.0
        return (self.net_worth_delta_amount / abs(self.net_worth_30d_ago)) * 100
    
    @rx.var
    def net_worth_delta_formatted(self) -> str:
        """Formatted delta text"""
        sign = "+" if self.net_worth_delta_amount >= 0 else ""
        return f"{sign}${abs(self.net_worth_delta_amount):,.0f} ({sign}{self.net_worth_delta_pct:.1f}%)"
    
    @rx.var
    def net_worth_insight(self) -> str:
        """One-line insight for net worth"""
        if self.net_worth_delta_amount > 0:
            return f"Up ${abs(self.net_worth_delta_amount):,.0f} vs last month"
        else:
            return f"Down ${abs(self.net_worth_delta_amount):,.0f} vs last month – check spending and debt"
    
    # ========== CASH & RUNWAY ==========
    
    @rx.var
    def cash_runway_months(self) -> float:
        """Calculate runway in months based on essential expenses"""
        if self.essential_monthly_expenses == 0:
            return 0.0
        return self.cash_accounts_balance / self.essential_monthly_expenses
    
    @rx.var
    def emergency_fund_progress_pct(self) -> float:
        """Calculate emergency fund progress percentage"""
        target = self.essential_monthly_expenses * self.emergency_fund_target_months
        if target == 0:
            return 0.0
        return (self.cash_accounts_balance / target) * 100
    
    @rx.var
    def cash_runway_color(self) -> str:
        """Determine color based on runway months"""
        if self.cash_runway_months < 1:
            return "red"
        elif self.cash_runway_months < 3:
            return "yellow"
        else:
            return "green"
    
    @rx.var
    def cash_runway_formatted(self) -> str:
        """Formatted runway display"""
        return f"{self.cash_runway_months:.1f} months (essential)"
    
    @rx.var
    def emergency_fund_progress_formatted(self) -> str:
        """Formatted emergency fund progress"""
        return f"Emergency fund: {self.cash_runway_months:.1f} / {self.emergency_fund_target_months} months"
    
    # ========== CASH FLOW ==========
    
    @rx.var
    def net_cash_flow(self) -> float:
        """Calculate net cash flow"""
        return self.month_income_total - self.month_expenses_total
    
    @rx.var
    def savings_rate_pct(self) -> float:
        """Calculate savings rate percentage"""
        if self.month_income_total == 0:
            return 0.0
        return (self.net_cash_flow / self.month_income_total) * 100
    
    @rx.var
    def cash_flow_formatted(self) -> str:
        """Formatted cash flow display"""
        sign = "+" if self.net_cash_flow >= 0 else ""
        return f"{sign}${abs(self.net_cash_flow):,.0f}"
    
    @rx.var
    def cash_flow_delta(self) -> str:
        """Delta display for cash flow"""
        return f"Income ${self.month_income_total:,.0f} · Expenses ${self.month_expenses_total:,.0f}"
    
    @rx.var
    def cash_flow_insight(self) -> str:
        """One-line insight for cash flow"""
        return f"Savings rate: {self.savings_rate_pct:.0f}%"
    
    # ========== CREDIT HEALTH ==========
    
    @rx.var
    def credit_utilization_pct(self) -> float:
        """Calculate credit utilization percentage"""
        if self.total_card_limit == 0:
            return 0.0
        return (self.total_card_balance / self.total_card_limit) * 100
    
    @rx.var
    def credit_health_label(self) -> str:
        """Determine credit health label"""
        if self.credit_utilization_pct < 10:
            return "Excellent"
        elif self.credit_utilization_pct < 30:
            return "Good"
        elif self.credit_utilization_pct < 50:
            return "Fair"
        else:
            return "Risky"
    
    @rx.var
    def credit_utilization_formatted(self) -> str:
        """Formatted credit utilization"""
        return f"{self.credit_utilization_pct:.0f}%"
    
    @rx.var
    def credit_balance_formatted(self) -> str:
        """Formatted credit balance display"""
        return f"Cards balance: ${self.total_card_balance:,.0f} / ${self.total_card_limit:,.0f}"
    
    @rx.var
    def credit_insight(self) -> str:
        """One-line insight for credit health"""
        return f"Credit health: {self.credit_health_label} (<{self.credit_utilization_pct:.0f}%)"
    
    # ========== DEBT CALCULATIONS ==========
    
    @rx.var
    def total_debt(self) -> float:
        """Calculate total debt"""
        return sum(d["balance"] for d in self.debts)
    
    @rx.var
    def monthly_debt_payments(self) -> float:
        """Calculate total monthly debt payments"""
        return sum(d["min_payment"] for d in self.debts)
    
    @rx.var
    def weighted_avg_apr(self) -> float:
        """Calculate weighted average APR"""
        total_balance = self.total_debt
        if total_balance == 0:
            return 0.0
        
        weighted_sum = sum(d["balance"] * d["apr"] for d in self.debts)
        return weighted_sum / total_balance
    
    @rx.var
    def debt_to_income_ratio(self) -> float:
        """Calculate debt-to-income ratio"""
        if self.month_income_total == 0:
            return 0.0
        return (self.monthly_debt_payments / self.month_income_total) * 100
    
    # ========== INVESTMENTS ==========
    
    @rx.var
    def total_investment_gain(self) -> float:
        """Calculate all-time investment gain"""
        return self.total_investments - self.total_contributions
    
    @rx.var
    def total_investment_gain_pct(self) -> float:
        """Calculate all-time investment gain percentage"""
        if self.total_contributions == 0:
            return 0.0
        return (self.total_investment_gain / self.total_contributions) * 100
    
    @rx.var
    def investment_1d_change_pct(self) -> float:
        """Calculate 1-day percentage change"""
        if self.total_investments == 0:
            return 0.0
        return (self.investments_1d_change / self.total_investments) * 100
    
    # ========== GOALS ==========
    
    @rx.var
    def goals_on_track_count(self) -> int:
        """Count how many goals are on track"""
        on_track = 0
        for goal in self.goals:
            progress = (goal["current_amount"] / goal["target_amount"]) * 100
            # Simple heuristic: on track if progress >= 50%
            if progress >= 50:
                on_track += 1
        return on_track
    
    @rx.var
    def goals_total_count(self) -> int:
        """Total number of goals"""
        return len(self.goals)
    
    @rx.var
    def goals_progress_formatted(self) -> str:
        """Formatted goals progress"""
        return f"{self.goals_on_track_count} / {self.goals_total_count}"
    
    # ========== BUDGET ANALYSIS ==========
    
    @rx.var
    def total_budget(self) -> float:
        """Calculate total budget"""
        return sum(self.category_budgets.values())
    
    @rx.var
    def budget_variance(self) -> float:
        """Calculate budget variance (actual - budgeted)"""
        actual = sum(self.category_spending.values())
        return actual - self.total_budget
    
    @rx.var
    def budget_variance_formatted(self) -> str:
        """Formatted budget variance"""
        if self.budget_variance < 0:
            return f"${abs(self.budget_variance):,.0f} under budget"
        else:
            return f"${self.budget_variance:,.0f} over budget"
    
    @rx.var
    def top_spending_category(self) -> str:
        """Identify top spending category"""
        if not self.category_spending:
            return "N/A"
        top_cat = max(self.category_spending, key=self.category_spending.get)
        amount = self.category_spending[top_cat]
        total = sum(self.category_spending.values())
        pct = (amount / total * 100) if total > 0 else 0
        return f"{top_cat} – ${amount:,.0f} ({pct:.0f}% of total)"
    
    # ========== ALERTS & INSIGHTS ==========
    
    @rx.var
    def active_alerts(self) -> List[Dict[str, str]]:
        """Generate list of active alerts based on rules"""
        alerts = []
        
        # Cash runway alert
        if self.cash_runway_months < 1.0:
            alerts.append({
                "type": "critical",
                "category": "Cash & Bills",
                "message": "Your cash runway is less than 1 month. Urgent action needed.",
            })
        
        # Credit utilization alert
        if self.credit_utilization_pct > 50:
            alerts.append({
                "type": "warning",
                "category": "Debt",
                "message": f"Credit utilization is {self.credit_utilization_pct:.0f}%. Consider paying down balances.",
            })
        
        # Budget overspending alert
        for cat, budget in self.category_budgets.items():
            if cat in self.category_spending:
                spent = self.category_spending[cat]
                if spent > budget * 0.9:
                    pct_used = (spent / budget) * 100
                    alerts.append({
                        "type": "warning",
                        "category": "Spending",
                        "message": f"{cat} at {pct_used:.0f}% of budget (${spent:,.0f} / ${budget:,.0f})",
                    })
        
        # Negative cash flow alert
        if self.net_cash_flow < 0:
            alerts.append({
                "type": "warning",
                "category": "Cash Flow",
                "message": f"Negative cash flow this month: {self.cash_flow_formatted}",
            })
        
        return alerts
