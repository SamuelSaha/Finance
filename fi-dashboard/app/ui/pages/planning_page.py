"""
Financial Goals & Planning Page - Ruthlessly Accurate & Premium
"""

import reflex as rx

# --- PREMIUM SVG COMPONENTS ---

def glowing_progress_bar(percentage, color="#4B7F64") -> rx.Component:
    """Custom Progress Bar with Glow"""
    return rx.box(
        rx.box(
            width=f"{percentage}%",
            height="100%",
            bg=color,
            border_radius="8px",
            box_shadow=f"0 0 8px {color}99",
            transition="width 1s ease-in-out",
        ),
        width="100%",
        height="16px",
        bg="#E5E7EB",
        border_radius="8px",
        overflow="hidden",
    )

# --- UI COMPONENTS ---

def planning_summary_card(title, value, sub_text, status_color=None):
    """Top summary cards for Planning page"""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color="#374151", font_size="14px", font_weight="500"),
                rx.icon("ellipsis", color="#9CA3AF", size=18, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.vstack(
                rx.text(value, color="#111827" if not status_color else status_color, font_size="28px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                rx.text(sub_text, color="#6B7280", font_size="13px", font_weight="500"),
                spacing="1",
                align="start",
            ),
            spacing="4",
            width="100%",
            height="100%",
        ),
        background="white",
        border_radius="16px",
        padding="24px",
        border="1px solid #F3F4F6",
        box_shadow="0 2px 4px rgba(0,0,0,0.02)",
        min_height="140px",
        height="auto",
    )

def goal_card(icon, title, current_amount, target_amount, percentage, status, status_color="#10B981"):
    """Individual Goal Progress Card"""
    
    status_bg = "#DCFCE7" # Default green bg
    if status == "Behind Schedule": status_bg = "#FEE2E2"; status_color = "#991B1B"
    if status == "Not Started": status_bg = "#F3F4F6"; status_color = "#374151"
    
    bar_color = "#4B7F64"
    if status == "Behind Schedule": bar_color = "#EF4444" # Red bar
    if status == "Not Started": bar_color = "#9CA3AF" # Grey bar

    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.hstack(
                    rx.box(
                        rx.icon(icon, size=20, color="#1F4A2F"),
                        bg="#D1FAE5", padding="8px", border_radius="10px"
                    ),
                    rx.text(title, font_size="16px", font_weight="600", color="#111827"),
                    align="center",
                    spacing="3",
                ),
                rx.box(
                    rx.text(status, font_size="11px", font_weight="600", color=status_color),
                    bg=status_bg, padding="4px 10px", border_radius="6px"
                ),
                justify="between",
                width="100%",
                align="center",
            ),
            
            rx.spacer(),
            
            rx.hstack(
                rx.hstack(
                    rx.text(current_amount, font_size="20px", font_weight="700", color="#111827"),
                    rx.text(f"of {target_amount}", font_size="13px", color="#6B7280", margin_top="4px"),
                    align="baseline",
                    spacing="1",
                ),
                rx.text(f"{percentage}%", font_size="14px", font_weight="600", color="#374151"),
                justify="between",
                width="100%",
                align="end",
            ),
            
            rx.box(
                glowing_progress_bar(percentage, color=bar_color),
                width="100%",
                margin_top="8px",
            ),
            
            spacing="4",
            width="100%",
            height="100%",
        ),
        background="white",
        border_radius="20px",
        padding="24px",
        border="1px solid #F3F4F6",
        box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
        min_height="200px",
        height="auto",
    )

def planning_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header
            rx.heading("Financial Goals & Planning", font_size="26px", font_weight="700", color="#111827", letter_spacing="-0.02em", margin_bottom="24px"),
            
            # Top Summary Cards
            rx.grid(
                planning_summary_card(
                    "Total Saved for Goals", 
                    "$35,000", 
                    "across 4 active goals"
                ),
                planning_summary_card(
                    "Next Goal Deadline", 
                    "Europe Trip", 
                    "In 5 months, $1,200 remaining"
                ),
                planning_summary_card(
                    "Overall Status", 
                    "On Track", 
                    "Need to save $850/mo total",
                    status_color="#15803D"
                ),
                columns=rx.breakpoints(initial="1", md="2", xl="3"),
                spacing="6",
                width="100%",
            ),
            
            # Goal Cards Grid
            rx.grid(
                goal_card(
                    "home", 
                    "Down Payment", 
                    "$25,000", 
                    "$60,000", 
                    41, 
                    "On Track"
                ),
                goal_card(
                    "shield-check", 
                    "Emergency Fund", 
                    "$8,000", 
                    "$15,000", 
                    53, 
                    "On Track"
                ),
                goal_card(
                    "plane", 
                    "Europe Trip", 
                    "$2,000", 
                    "$3,200", 
                    62, 
                    "Behind Schedule"
                ),
                goal_card(
                    "car", 
                    "New Car", 
                    "$0", 
                    "$25,000", 
                    0, 
                    "Not Started"
                ),
                columns=rx.breakpoints(initial="1", md="2"),
                spacing="6",
                width="100%",
                margin_top="24px",
            ),
            
            spacing="8",
            width="100%",
        ),
        padding="32px",
        width="100%",
        height="100%",
        background="#F9FAFB",
    )
