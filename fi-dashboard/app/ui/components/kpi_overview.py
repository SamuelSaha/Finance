"""
KPI Overview Component
4 key performance indicator cards for dashboard.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, RADII, SHADOWS, TYPOGRAPHY, GRADIENTS

def kpi_card_new(
    title: str,
    value: str,
    subtitle: str,
    gradient: str,
    icon: str = "trending-up",
) -> rx.Component:
    """Enhanced KPI card with gradient background."""
    return rx.box(
        rx.vstack(
            # Top row: value + icon
            rx.hstack(
                rx.text(
                    value,
                    font_size=TYPOGRAPHY["text_2xl"],
                    font_weight=TYPOGRAPHY["weight_bold"],
                    color=COLORS["text_main"],
                    letter_spacing=TYPOGRAPHY["tracking_tight"],
                ),
                rx.spacer(),
                rx.box(
                    rx.icon(icon, size=14),
                    bg="rgba(255, 255, 255, 0.6)",
                    border_radius=RADII["pill"],
                    padding="4px 8px",
                ),
                width="100%",
                align="center",
            ),
            # Title
            rx.text(
                title,
                font_size=TYPOGRAPHY["text_base"],
                color=COLORS["text_muted"],
                margin_top=SPACING["xs"],
            ),
            # Subtitle
            rx.text(
                subtitle,
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
                margin_top=SPACING["xs"],
            ),
            # Placeholder chart area
            rx.box(
                bg="rgba(255, 255, 255, 0.3)",
                border_radius=SPACING["md"],
                height="38px",
                margin_top=SPACING["sm"],
                width="100%",
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        background=gradient,
        border_radius=RADII["md"],
        padding="16px 18px",
        box_shadow=SHADOWS["sm"],
        width="100%",
        min_width=["100%", "180px", "200px"],
    )

def kpi_overview() -> rx.Component:
    """Responsive grid of 4 KPI cards."""
    return rx.vstack(
        rx.hstack(
            rx.text(
                "Quick Overview",
                font_size=TYPOGRAPHY["text_lg"],
                font_weight=TYPOGRAPHY["weight_semibold"],
                color=COLORS["text_main"],
            ),
            rx.spacer(),
            rx.link(
                rx.text("View All", font_size="12px", color=COLORS["accent_teal"]),
                href="#",
            ),
            align="center",
            width="100%",
            margin_bottom=SPACING["md"],
        ),
        rx.grid(
            kpi_card_new("Net Worth", "€45,280", "+5.2% vs last month", GRADIENTS["mint"]),
            kpi_card_new("Savings Rate", "32%", "28% last month", GRADIENTS["lime"]),
            kpi_card_new("Liquidity", "8.5 mo", "Emergency fund ready", GRADIENTS["peach"]),
            kpi_card_new("FI Progress", "15%", "Passive income coverage", GRADIENTS["teal"]),
            columns="4",  # Fixed 4 columns
            spacing="5",  # lg: 16px
            width="100%",
        ),
        spacing="2",
        width="100%",
    )
