"""
My Balances Page
Shows all accounts with balances and net worth summary.
"""

import reflex as rx
from app.ui.layout import layout
from app.ui.ui_components import card, section_header
from app.ui.design_tokens import COLORS, SPACING, RADII, TYPOGRAPHY, GRADIENTS

# Mock account data
ACCOUNTS = [
    {"name": "Revolut EUR", "type": "checking", "balance": 5580.00, "icon": "credit-card"},
    {"name": "Boursorama Checking", "type": "checking", "balance": 4339.99, "icon": "credit-card"},
    {"name": "Fortuneo PEA", "type": "brokerage", "balance": 18500.00, "icon": "trending-up"},
    {"name": "Trade Republic", "type": "brokerage", "balance": 12400.00, "icon": "bar-chart"},
    {"name": "Cash Wallet", "type": "cash", "balance": 175.00, "icon": "dollar-sign"},
]

NET_WORTH = {
    "total_assets": 40994.99,
    "total_liabilities": 0,
    "net_worth": 40994.99,
}

def account_item(name: str, type_str: str, balance: float, icon: str) -> rx.Component:
    """Single account row."""
    return rx.hstack(
        rx.icon(icon, size=20, color=COLORS["accent_teal"]),
        rx.vstack(
            rx.text(name, font_size=TYPOGRAPHY["text_md"], font_weight=TYPOGRAPHY["weight_semibold"], color=COLORS["text_main"]),
            rx.text(type_str.capitalize(), font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
            spacing="1",
            align="start",
        ),
        rx.spacer(),
        rx.text(f"€{balance:,.2f}", font_size=TYPOGRAPHY["text_lg"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_main"]),
        bg=COLORS["surface_pill"],
        border_radius=RADII["sm"],
        padding="12px 16px",
        width="100%",
        align="center",
    )

def balances_page() -> rx.Component:
    """My Balances page with account listing."""
    return layout(
        rx.vstack(
            section_header("My Balances"),
            
            # Summary cards
            rx.grid(
                card(
                    rx.vstack(
                        rx.text("Total Assets", font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
                        rx.text(f"€{NET_WORTH['total_assets']:,.2f}", font_size=TYPOGRAPHY["text_2xl"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_main"]),
                        spacing="1",
                        align="start",
                    ),
                    bg=GRADIENTS["mint"],
                ),
                card(
                    rx.vstack(
                        rx.text("Liabilities", font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
                        rx.text(f"€{NET_WORTH['total_liabilities']:,.2f}", font_size=TYPOGRAPHY["text_2xl"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_main"]),
                        spacing="1",
                        align="start",
                    ),
                    bg=GRADIENTS["peach"],
                ),
                card(
                    rx.vstack(
                        rx.text("Net Worth", font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
                        rx.text(f"€{NET_WORTH['net_worth']:,.2f}", font_size=TYPOGRAPHY["text_2xl"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_main"]),
                        spacing="1",
                        align="start",
                    ),
                    bg=GRADIENTS["teal"],
                ),
                columns="3",
                spacing="5",
                width="100%",
            ),
            
            # Accounts list
            card(
                section_header("All Accounts"),
                rx.vstack(
                    *[account_item(acc["name"], acc["type"], acc["balance"], acc["icon"]) for acc in ACCOUNTS],
                    spacing="3",
                    width="100%",
                ),
            ),
            
            spacing="6",
            width="100%",
        )
    )
