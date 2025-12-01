"""
Layout wrapper for FI Dashboard
Provides the outer shell with sidebar and topbar.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, LAYOUT, RADII, SHADOWS, SPACING
from app.ui.sidebar import sidebar
from app.ui.topbar import topbar

def layout(page_content: rx.Component) -> rx.Component:
    """
    Responsive main layout shell with:
    - Soft grey outer background
    - White centered container (responsive max-width)
    - Two-column grid on desktop, stacked on mobile
    """
    return rx.box(
        # Outer grey background
        rx.box(
            # Inner white container
            rx.box(
                # Two-column grid (responsive)
                rx.box(
                    # Left: Sidebar
                    sidebar(),
                    
                    # Right: Content area
                    rx.box(
                        topbar(),
                        page_content,
                        flex="1",
                        padding=SPACING["lg"],
                    ),
                    
                    display="grid",
                    grid_template_columns=[
                        "1fr",  # Mobile: stacked
                        "1fr",  # Tablet: stacked
                        f"{LAYOUT['sidebar_width']} 1fr",  # Desktop: sidebar + content
                    ],
                    column_gap=LAYOUT["grid_gap"],
                    width="100%",
                ),
                
                max_width=["100%", "100%", "95vw", LAYOUT["shell_max_width"]],
                margin_x="auto",
                padding_x=[SPACING["md"], SPACING["lg"], LAYOUT["shell_padding_x"]],
                padding_y=[SPACING["lg"], SPACING["xl"], LAYOUT["shell_padding_y"]],
                bg="white",
                border_radius=[0, 0, RADII["lg"]],
                box_shadow=[None, None, SHADOWS["lg"]],
            ),
            
            bg=COLORS["bg_app"],
            min_height="100vh",
            padding=[0, 0, f"{LAYOUT['shell_margin']} 0"],
        ),
    )

