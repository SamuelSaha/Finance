"""
Recurring Items Page
Shows all recurring income/expenses with frequency and next due dates.
"""

import reflex as rx
from app.ui.layout import layout
from app.ui.ui_components import card, section_header, chip
from app.ui.design_tokens import COLORS, SPACING, RADII, TYPOGRAPHY

# Mock recurring data
RECURRING_ITEMS = [
    {"name": "Spotify", "amount": 9.99, "frequency": "monthly", "next_due": "Dec 5", "category": "Subscription", "direction": "expense"},
    {"name": "Rent", "amount": 950.00, "frequency": "monthly", "next_due": "Dec 1", "category": "Housing", "direction": "expense"},
    {"name": "Revolut → PEA", "amount": 500.00, "frequency": "monthly", "next_due": "Dec 15", "category": "Savings", "direction": "transfer"},
    {"name": "Gym Membership", "amount": 29.90, "frequency": "monthly", "next_due": "Dec 10", "category": "Health", "direction": "expense"},
    {"name": "Netflix", "amount": 15.99, "frequency": "monthly", "next_due": "Dec 8", "category": "Subscription", "direction": "expense"},
]

SUMMARY = {
    "total_expenses_month": 1005.88,
    "total_savings_month": 500.00,
    "pct_of_income": 30.2,
}

def recurring_item_row(name: str, amount: float, frequency: str, next_due: str, category: str, direction: str) -> rx.Component:
    """Single recurring item row."""
    color = COLORS["accent_red"] if direction == "expense" else COLORS["accent_teal"]
    sign = "−" if direction == "expense" else "→"
    
    return rx.hstack(
        rx.vstack(
            rx.text(name, font_size=TYPOGRAPHY["text_md"], font_weight=TYPOGRAPHY["weight_semibold"], color=COLORS["text_main"]),
            rx.hstack(
                rx.text(f"{frequency} • Next: {next_due}", font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
                chip(category, text_color=COLORS["text_muted"]),
                spacing="2",
            ),
            spacing="1",
            align="start",
        ),
        rx.spacer(),
        rx.text(f"{sign}€{amount:.2f}", font_size=TYPOGRAPHY["text_lg"], font_weight=TYPOGRAPHY["weight_bold"], color=color),
        bg=COLORS["surface_pill"],
        border_radius=RADII["sm"],
        padding="12px 16px",
        width="100%",
        align="center",
    )

def recurring_page() -> rx.Component:
    """Recurring items page."""
    return layout(
        rx.vstack(
            section_header("Recurring Items"),
            
            # Summary banners
            card(
                rx.vstack(
                    rx.text(f"Recurring Expenses: €{SUMMARY['total_expenses_month']:.2f} ({SUMMARY['pct_of_income']:.1f}% of income)", 
                           font_size=TYPOGRAPHY["text_lg"], color=COLORS["text_main"]),
                    rx.text(f"Automatic Savings: €{SUMMARY['total_savings_month']:.2f} / month", 
                           font_size=TYPOGRAPHY["text_md"], color=COLORS["accent_teal"]),
                    spacing="2",
                ),
                bg=COLORS["accent_mint_soft"],
            ),
            
            # Recurring items list
            card(
                rx.vstack(
                    *[recurring_item_row(item["name"], item["amount"], item["frequency"], item["next_due"], item["category"], item["direction"]) 
                      for item in RECURRING_ITEMS],
                    spacing="3",
                    width="100%",
                ),
            ),
            
            spacing="6",
            width="100%",
        )
    )
