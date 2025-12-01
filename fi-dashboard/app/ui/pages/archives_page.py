"""
Archives Page - Completed goals and closed accounts
"""

import reflex as rx
from app.ui.layout import layout
from app.ui.ui_components import card, section_header, chip
from app.ui.design_tokens import COLORS, TYPOGRAPHY, RADII

# Mock archive data
ARCHIVED_ITEMS = [
    {"name": "Emergency Fund Goal", "type": "Savings Goal", "date": "Completed: Oct 2024", "amount": 10000.00},
    {"name": "Student Loan", "type": "Debt", "date": "Paid off: Sep 2024", "amount": 15000.00},
    {"name": "Old Credit Card", "type": "Account", "date": "Closed: Aug 2024", "amount": 0},
]

def archive_item_row(name: str, type_str: str, date: str, amount: float) -> rx.Component:
    """Single archived item row."""
    return rx.hstack(
        rx.icon("check-check", size=20, color=COLORS["accent_teal"]),
        rx.vstack(
            rx.text(name, font_size=TYPOGRAPHY["text_md"], font_weight=TYPOGRAPHY["weight_semibold"], color=COLORS["text_main"]),
            rx.hstack(
                chip(type_str, text_color=COLORS["text_muted"]),
                rx.text(date, font_size=TYPOGRAPHY["text_sm"], color=COLORS["text_soft"]),
                spacing="2",
            ),
            spacing="1",
            align="start",
        ),
        rx.spacer(),
        rx.text(f"€{amount:,.0f}" if amount > 0 else "—", font_size=TYPOGRAPHY["text_lg"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_muted"]),
        bg=COLORS["surface_pill"],
        border_radius=RADII["sm"],
        padding="12px 16px",
        width="100%",
        align="center",
    )

def archives_page() -> rx.Component:
    """Archives page showing completed/closed items."""
    return layout(
        rx.vstack(
            section_header("Archives"),
            
            card(
                rx.vstack(
                    *[archive_item_row(item["name"], item["type"], item["date"], item["amount"]) for item in ARCHIVED_ITEMS],
                    spacing="3",
                    width="100%",
                ),
            ),
            
            spacing="6",
            width="100%",
        )
    )
