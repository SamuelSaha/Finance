"""
Statements Page - Monthly financial statements
"""

import reflex as rx
from app.ui.layout import layout
from app.ui.ui_components import card, section_header
from app.ui.design_tokens import COLORS, TYPOGRAPHY, RADII

# Mock statements data
STATEMENTS = [
    {"month": "Nov 2024", "income": 4950.00, "expenses": 2104.50, "savings_rate": 57.5, "net_worth": 40994.99},
    {"month": "Oct 2024", "income": 4850.00, "expenses": 2850.00, "savings_rate": 41.2, "net_worth": 39140.49},
    {"month": "Sep 2024", "income": 4750.00, "expenses": 2650.00, "savings_rate": 44.2, "net_worth": 37140.49},
]

def statement_row(month: str, income: float, expenses: float, savings_rate: float, net_worth: float) -> rx.Component:
    """Single month statement row."""
    return rx.box(
        rx.grid(
            rx.vstack(
                rx.text("Month", font_size=TYPOGRAPHY["text_xs"], color=COLORS["text_soft"]),
                rx.text(month, font_size=TYPOGRAPHY["text_md"], font_weight=TYPOGRAPHY["weight_semibold"], color=COLORS["text_main"]),
                spacing="1",
            ),
            rx.vstack(
                rx.text("Income", font_size=TYPOGRAPHY["text_xs"], color=COLORS["text_soft"]),
                rx.text(f"€{income:,.0f}", font_size=TYPOGRAPHY["text_md"], color=COLORS["accent_teal"]),
                spacing="1",
            ),
            rx.vstack(
                rx.text("Expenses", font_size=TYPOGRAPHY["text_xs"], color=COLORS["text_soft"]),
                rx.text(f"€{expenses:,.0f}", font_size=TYPOGRAPHY["text_md"], color=COLORS["text_main"]),
                spacing="1",
            ),
            rx.vstack(
                rx.text("Savings Rate", font_size=TYPOGRAPHY["text_xs"], color=COLORS["text_soft"]),
                rx.text(f"{savings_rate:.1f}%", font_size=TYPOGRAPHY["text_md"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["accent_teal"]),
                spacing="1",
            ),
            rx.vstack(
                rx.text("Net Worth", font_size=TYPOGRAPHY["text_xs"], color=COLORS["text_soft"]),
                rx.text(f"€{net_worth:,.0f}", font_size=TYPOGRAPHY["text_md"], color=COLORS["text_main"]),
                spacing="1",
            ),
            columns="5",
            spacing="4",
            width="100%",
        ),
        bg=COLORS["surface_pill"],
        border_radius=RADII["sm"],
        padding="12px 16px",
        width="100%",
    )

def statements_page() -> rx.Component:
    """Statements page showing monthly financial summaries."""
    return layout(
        rx.vstack(
            section_header("Monthly Statements"),
            
            card(
                rx.vstack(
                    *[statement_row(s["month"], s["income"], s["expenses"], s["savings_rate"], s["net_worth"]) for s in STATEMENTS],
                    spacing="3",
                    width="100%",
                ),
            ),
            
            spacing="6",
            width="100%",
        )
    )
