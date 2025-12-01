"""
My Box Page - Assets, warranties, insurance, contracts
"""

import reflex as rx
from app.ui.layout import layout
from app.ui.ui_components import card, section_header, chip
from app.ui.design_tokens import COLORS, TYPOGRAPHY, RADII

# Mock items data
BOX_ITEMS = [
    {"name": "MacBook Pro", "type": "Physical Asset", "value": 2400.00, "date": "Purchased: Mar 2023"},
    {"name": "Camera (Sony A7)", "type": "Physical Asset", "value": 1800.00, "date": "Purchased: Jan 2023"},
    {"name": "Home Insurance", "type": "Insurance", "value": 450.00, "date": "Renews: Feb 2025"},
    {"name": "Car Warranty", "type": "Warranty", "value": 0, "date": "Expires: Jun 2025"},
]

def box_item_row(name: str, type_str: str, value: float, date: str) -> rx.Component:
    """Single box item row."""
    return rx.hstack(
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
        rx.text(f"€{value:,.0f}" if value > 0 else "—", font_size=TYPOGRAPHY["text_lg"], font_weight=TYPOGRAPHY["weight_bold"], color=COLORS["text_main"]),
        bg=COLORS["surface_pill"],
        border_radius=RADII["sm"],
        padding="12px 16px",
        width="100%",
        align="center",
    )

def mybox_page() -> rx.Component:
    """My Box page showing assets and documents."""
    return layout(
        rx.vstack(
            section_header("My Box"),
            
            card(
                rx.vstack(
                    *[box_item_row(item["name"], item["type"], item["value"], item["date"]) for item in BOX_ITEMS],
                    spacing="3",
                    width="100%",
                ),
            ),
            
            spacing="6",
            width="100%",
        )
    )
