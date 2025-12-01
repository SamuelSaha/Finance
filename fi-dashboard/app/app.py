import reflex as rx
from app.ui.layout import layout
from app.ui.full_layout import full_width_layout

# Import state to ensure it's registered
from app.state.base_state import State
from app.state.finance_state import FinanceState

# Import Pages
from app.ui.pages.upload_page import upload_page
from app.ui.pages.executive_page import executive_page
from app.ui.pages.analytics_page import analytics_page
from app.ui.pages.wealth_page import wealth_page
from app.ui.pages.scenario_page import scenario_page
from app.ui.pages.dashboard_page import dashboard_page
from app.ui.pages.cash_flow_page import cash_flow_page
from app.ui.pages.investments_page import investments_page
from app.ui.pages.debt_page import debt_page
from app.ui.pages.planning_page import planning_page

# New navigation pages
from app.ui.pages.balances_page import balances_page
from app.ui.pages.recurring_page import recurring_page
from app.ui.pages.statements_page import statements_page
from app.ui.pages.mybox_page import mybox_page
from app.ui.pages.archives_page import archives_page

def index() -> rx.Component:
    """Main dashboard page - Full width/height responsive dashboard"""
    return full_width_layout(dashboard_page())

def cash_flow() -> rx.Component:
    """Cash Flow page"""
    return full_width_layout(cash_flow_page())

def investments() -> rx.Component:
    """Investments page"""
    return full_width_layout(investments_page())

def debt() -> rx.Component:
    """Debt page"""
    return full_width_layout(debt_page())

def planning() -> rx.Component:
    """Planning page"""
    return full_width_layout(planning_page())

app = rx.App()

# Main Routes
app.add_page(index, route="/")
app.add_page(cash_flow, route="/cash-flow")
app.add_page(investments, route="/investments")
app.add_page(debt, route="/debt")
app.add_page(planning, route="/planning")
app.add_page(upload_page, route="/upload")
app.add_page(executive_page, route="/executive")
app.add_page(analytics_page, route="/analytics")
app.add_page(wealth_page, route="/wealth")
app.add_page(scenario_page, route="/scenario")

# Secondary Routes
app.add_page(balances_page, route="/balances")
app.add_page(recurring_page, route="/recurring")
app.add_page(statements_page, route="/statements")
app.add_page(mybox_page, route="/mybox")
app.add_page(archives_page, route="/archives")
