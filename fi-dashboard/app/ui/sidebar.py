"""
Sidebar Component for FI Dashboard
Navigation, expense groups, and income sources.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, LAYOUT
from app.ui.ui_components import nav_item

def sidebar() -> rx.Component:
    """Sidebar with navigation matching the route model."""
    return rx.box(
        rx.vstack(
            # Window controls (macOS style dots)
            rx.hstack(
                rx.box(width="12px", height="12px", border_radius="50%", bg="#ff5f56"),
                rx.box(width="12px", height="12px", border_radius="50%", bg="#ffbd2e"),
                rx.box(width="12px", height="12px", border_radius="50%", bg="#27c93f"),
                spacing="2",
                margin_bottom=SPACING["xl"],
            ),
            
            # Main Navigation
            rx.vstack(
                rx.text(
                    "Main Menu",
                    font_size="12px",
                    font_weight="600",
                    color="#9CA3AF",
                    margin_bottom="8px",
                    text_transform="uppercase"
                ),
                rx.link(
                    nav_item("Overview", "layout-dashboard", active=rx.State.router.page.path == "/"),
                    href="/",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Cash Flow", "banknote", active=rx.State.router.page.path == "/cash-flow"),
                    href="/cash-flow",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Investments", "trending-up", active=rx.State.router.page.path == "/investments"),
                    href="/investments",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Debt & Credit", "credit-card", active=rx.State.router.page.path == "/debt"),
                    href="/debt",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Goals & Planning", "target", active=rx.State.router.page.path == "/planning"),
                    href="/planning",
                    width="100%",
                    text_decoration="none"
                ),
                spacing="1",
                align="stretch",
                width="100%",
                margin_bottom=SPACING["2xl"],
            ),
            
            # Tools Section
            rx.vstack(
                rx.text(
                    "Tools",
                    font_size="12px",
                    font_weight="600",
                    color="#9CA3AF",
                    margin_bottom="8px",
                    text_transform="uppercase"
                ),
                rx.link(
                    nav_item("Upload Data", "upload", active=rx.State.router.page.path == "/upload"),
                    href="/upload",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Scenario Builder", "flask-conical", active=rx.State.router.page.path == "/scenario"),
                    href="/scenario",
                    width="100%",
                    text_decoration="none"
                ),
                rx.link(
                    nav_item("Analytics", "bar-chart-2", active=rx.State.router.page.path == "/analytics"),
                    href="/analytics",
                    width="100%",
                    text_decoration="none"
                ),
                spacing="1",
                align="stretch",
                width="100%",
            ),
            
            spacing="0",
            align="start",
            width="100%",
        ),
        
        width=LAYOUT["sidebar_width"],
        bg="white",
        padding="20px",
        border_radius="20px",
        box_shadow="0 2px 10px rgba(0,0,0,0.05)",
        height="100%",
    )
