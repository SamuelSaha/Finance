"""
Top bar Component
Header with search, actions, navigation, and user profile.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING

def topbar() -> rx.Component:
    """Top header bar matching reference design."""
    return rx.box(
        rx.hstack(
            # Search bar
            rx.hstack(
                rx.icon("search", size=20, color="#999"),
                rx.input(
                    placeholder="Search..",
                    border="none",
                    background="none",
                    outline="none",
                    width="100%",
                    font_size="14px",
                ),
                bg="#f8f8f8",
                padding="10px 15px",
                border_radius="10px",
                width="300px",
                spacing="3",
            ),
            
            # Spacer
            rx.spacer(),
            
            # Header actions
            rx.hstack(
                rx.icon("bookmark", size=20, cursor="pointer"),
                rx.icon("mail", size=20, cursor="pointer"),
                rx.icon("ellipsis-vertical", size=20, cursor="pointer"),
                spacing="5",
            ),
            
            # Navigation tabs
            rx.hstack(
                rx.text("Cards", font_size="14px", color="#666", cursor="pointer"),
                rx.text("Invoices", font_size="14px", color="#666", cursor="pointer"),
                spacing="7",
                margin_left="30px",
            ),
            
            # User profile
            rx.hstack(
                rx.text("Hi, Sara", font_size="14px"),
                rx.box(
                    width="40px",
                    height="40px",
                    border_radius="50%",
                    background="linear-gradient(135deg, #f4a261, #e76f51)",
                ),
                spacing="3",
                margin_left="30px",
            ),
            
            width="100%",
            align="center",
        ),
        bg="white",
        padding="15px 25px",
        border_radius="15px",
        box_shadow="0 2px 10px rgba(0,0,0,0.05)",
        margin_bottom="30px",
    )
