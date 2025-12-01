"""
My Balance Card Component
Shows total cash balance with institution breakdown.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, GRADIENTS, RADII, SHADOWS, TYPOGRAPHY

# Mock data for balance breakdown
BALANCE_DATA = {
    "total": 12394.99,
    "breakdown": [
        ("Revolut", 45),
        ("Boursorama", 35),
        ("Fortuneo", 20),
    ],
    "primary_account": "Revolut Premium",
}

def my_balance_card() -> rx.Component:
    """Large card showing total balance and institution breakdown."""
    return rx.vstack(
        rx.hstack(
            rx.text("My Balance", font_size="11px", color="white", opacity="0.9"),
            rx.spacer(),
            justify="between",
            width="100%",
        ),
        rx.text(
            f"€{BALANCE_DATA['total']:,.2f}",
            font_size="28px",
            color="white",
            font_weight="700",
            margin_top=SPACING["sm"],
        ),
        # Institution breakdown
        rx.text(
            " • ".join([f"{name} {pct}%" for name, pct in BALANCE_DATA["breakdown"]]),
            font_size="12px",
            color="rgba(255,255,255,0.8)",
            margin_top=SPACING["xs"],
        ),
        rx.text(
            f"Primary: {BALANCE_DATA['primary_account']}",
            font_size="11px",
            color="rgba(255,255,255,0.7)",
            margin_top=SPACING["md"],
        ),
        # Thin progress bar showing breakdown
        rx.hstack(
            *[
                rx.box(
                    width=f"{pct}%",
                    height="4px",
                    bg="rgba(255,255,255,0.5)",
                    border_radius="2px",
                )
                for _, pct in BALANCE_DATA["breakdown"]
            ],
            width="100%",
            spacing="1",
            margin_top=SPACING["sm"],
        ),
        background=GRADIENTS["teal"],
        border_radius="24px",
        padding="18px 20px",
        box_shadow="0 12px 24px rgba(107, 158, 154, 0.2)",
        width=["100%", "100%", "320px"],
        height="180px",
        justify="start",
    )
