"""
Debt & Credit Management Page - Ruthlessly Accurate & Premium
"""

import reflex as rx
from app.ui.ui_components import chart_card, time_range_picker, metric_card
from backend.domain.contracts import TimeRangePreset, DebtStrategy

# --- PREMIUM SVG CHART COMPONENTS ---

def burndown_chart_svg(strategy: DebtStrategy = DebtStrategy.MINIMUM_PAYMENT) -> rx.Component:
    """Liability Amortization Projection"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 800 300" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="burndown-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#4B7F64" stop-opacity="0.2"/>
                    <stop offset="100%" stop-color="#4B7F64" stop-opacity="0"/>
                </linearGradient>
                <filter id="glow-line">
                    <feDropShadow dx="0" dy="0" stdDeviation="2" flood-color="#4B7F64" flood-opacity="0.5"/>
                </filter>
            </defs>
            
            <!-- Grid Lines -->
            <line x1="0" y1="50" x2="800" y2="50" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="125" x2="800" y2="125" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="200" x2="800" y2="200" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="275" x2="800" y2="275" stroke="#F3F4F6" stroke-width="1" />
            
            <!-- Y Axis Labels -->
            <text x="-10" y="50" text-anchor="end" font-size="10" fill="#9CA3AF">$100,000</text>
            <text x="-10" y="125" text-anchor="end" font-size="10" fill="#9CA3AF">$75,000</text>
            <text x="-10" y="200" text-anchor="end" font-size="10" fill="#9CA3AF">$50,000</text>
            <text x="-10" y="275" text-anchor="end" font-size="10" fill="#9CA3AF">$25,000</text>
            
            <!-- X Axis Labels -->
            <text x="0" y="295" text-anchor="start" font-size="11" fill="#6B7280">Present</text>
            <text x="800" y="295" text-anchor="end" font-size="11" fill="#6B7280">Future</text>

            <!-- Current Path (Solid Line) -->
            <path d="M0,50 L800,250" stroke="#3A6B50" stroke-width="3" fill="none" stroke-linecap="round" />
            
            <!-- Optimized Path (Dashed Line) -->
            <path d="M0,50 Q400,150 600,275" stroke="#4ade80" stroke-width="3" fill="none" stroke-dasharray="6 4" stroke-linecap="round" filter="url(#glow-line)" />

            <!-- Intersection Point -->
            <circle cx="600" cy="200" r="5" fill="#3A6B50" stroke="white" stroke-width="2" />
            <circle cx="600" cy="275" r="5" fill="#4ade80" stroke="white" stroke-width="2" />
            
            <!-- Vertical Line at Optimization -->
            <line x1="600" y1="50" x2="600" y2="275" stroke="#9CA3AF" stroke-width="1" stroke-dasharray="4 4" />
            
            <!-- Annotation Box -->
            <g transform="translate(615, 150)">
                <rect x="0" y="0" width="160" height="60" rx="6" fill="#E8F4EE" stroke="#3A6B50" stroke-width="1" />
                <text x="10" y="20" font-size="11" font-weight="600" fill="#1F2937">Debt Free Date:</text>
                <text x="10" y="35" font-size="11" fill="#374151">Mar 2028 (Current) vs.</text>
                <text x="10" y="50" font-size="11" fill="#374151">Nov 2026 (Optimized)</text>
            </g>
        </svg>
        """
    )

def credit_score_gauge_svg() -> rx.Component:
    """Credit Score Gauge"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 200 120" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="score-grad" x1="0" y1="0" x2="1" y2="0">
                    <stop offset="0%" stop-color="#EF4444" />
                    <stop offset="50%" stop-color="#FBBF24" />
                    <stop offset="100%" stop-color="#10B981" />
                </linearGradient>
            </defs>
            
            <!-- Background Track -->
            <path d="M20,100 A80,80 0 1,1 180,100" fill="none" stroke="#E5E7EB" stroke-width="12" stroke-linecap="round" />
            
            <!-- Score Arc (785 is roughly 80% progress) -->
            <path d="M20,100 A80,80 0 1,1 165,45" fill="none" stroke="url(#score-grad)" stroke-width="12" stroke-linecap="round" />
            
            <!-- Text -->
            <text x="100" y="85" text-anchor="middle" font-size="36" font-weight="700" fill="#111827">785</text>
            <text x="100" y="105" text-anchor="middle" font-size="14" font-weight="500" fill="#374151">Excellent</text>
            <text x="100" y="120" text-anchor="middle" font-size="10" fill="#9CA3AF">FICO® Score 8 (300-850)</text>
        </svg>
        """
    )

# --- UI COMPONENTS ---

def debt_card(title, value, sub_text, sub_color="#059669"):
    """Top row cards for Debt page"""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color="#374151", font_size="14px", font_weight="500"),
                rx.icon("ellipsis", color="#9CA3AF", size=18, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.vstack(
                rx.text(value, color="#111827", font_size="28px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                rx.text(sub_text, color=sub_color, font_size="13px", font_weight="500"),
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
        height="140px",
    )

def liability_row(account, type_str, apr_str, balance, min_payment, due_date):
    """Row for Active Liabilities Table"""
    # Parse APR for color logic
    try:
        apr_val = float(apr_str.replace("%", ""))
    except:
        apr_val = 0
        
    apr_color = "#059669" # Green
    apr_bg = "#D1FAE5"
    if apr_val > 5: 
        apr_color = "#D97706" # Orange
        apr_bg = "#FEF3C7"
    if apr_val > 15: 
        apr_color = "#DC2626" # Red
        apr_bg = "#FEE2E2"

    return rx.grid(
        rx.text(account, font_weight="600", color="#111827", font_size="13px"),
        rx.text(type_str, color="#6B7280", font_size="13px"),
        rx.box(
            rx.text(apr_str, font_size="11px", font_weight="600", color=apr_color),
            bg=apr_bg, padding="2px 8px", border_radius="6px", width="fit-content"
        ),
        rx.text(balance, font_weight="600", color="#111827", font_size="13px"),
        rx.text(min_payment, color="#6B7280", font_size="13px"),
        rx.text(due_date, color="#6B7280", font_size="13px"),
        grid_template_columns="1.5fr 1fr 0.8fr 1.2fr 1fr 1fr",
        width="100%",
        min_width="700px",
        align_items="center",
        padding_y="12px",
        border_bottom="1px solid #F9FAFB",
        _hover={"bg": "#F9FAFB"},
    )

def utilization_row(card_name, utilization, warning_level="low"):
    """Utilization progress bar row"""
    color = "#10B981" # Green
    if warning_level == "medium": color = "#F59E0B" # Orange
    if warning_level == "high": color = "#EF4444" # Red
    
    return rx.vstack(
        rx.hstack(
            rx.text(card_name, font_size="12px", font_weight="500", color="#374151"),
            rx.spacer(),
            rx.hstack(
                rx.icon("triangle-alert", size=12, color=color) if warning_level != "low" else rx.box(),
                rx.text(f"{utilization}%", font_size="12px", font_weight="600", color=color),
                spacing="1",
                align="center",
            ),
            width="100%",
        ),
        rx.box(
            rx.box(width=f"{utilization}%", height="100%", bg=color, border_radius="4px"),
            width="100%", height="6px", bg="#F3F4F6", border_radius="4px"
        ),
        spacing="2",
        width="100%",
    )

def debt_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header
            rx.heading("Debt & Credit Management", font_size="26px", font_weight="700", color="#111827", letter_spacing="-0.02em", margin_bottom="24px"),
            
            # Top Cards
            rx.grid(
                metric_card("Total Debt Balance", "$94,750", "↓ $1,200", "green"),
                # Formula: sum(balance_i * apr_i) / sum(balance_i)
                metric_card("Avg. Interest Rate", "5.2%", "APR", "gray"),
                # Formula: sum(payment.amount where payment.dueDate in [today, today+30])
                metric_card("Next 30 Days Liabilities", "$2,450", "Due Soon", "red"),
                columns=rx.breakpoints(initial="1", md="2", xl="3"),
                spacing="6",
                width="100%",
            ),
            
            # Main Chart Section
            # Main Chart Section
            chart_card(
                title="Liability Amortization Projection",
                controls=time_range_picker(
                    [TimeRangePreset.ONE_YEAR, TimeRangePreset.FIVE_YEARS, TimeRangePreset.FULL_TERM],
                    selected=TimeRangePreset.FULL_TERM
                ),
                content=rx.box(
                    burndown_chart_svg(strategy=DebtStrategy.SNOWBALL),
                    width="100%",
                    height="100%",
                    min_height="260px",
                    overflow="hidden",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                footer=rx.hstack(
                    rx.hstack(rx.box(width="10px", height="10px", bg="#3A6B50", border_radius="3px"), rx.text("Current Path (Min Payments)", font_size="12px", color="#374151")),
                    rx.hstack(rx.box(width="10px", height="10px", bg="#4ade80", border_radius="3px"), rx.text("Debt Snowball (Optimized)", font_size="12px", color="#374151")),
                    spacing="4",
                    justify="center",
                    width="100%",
                ),
                min_height="360px",
                chart_height="260px",
            ),
            
            # Bottom Row
            rx.grid(
                # Active Liabilities Table
                chart_card(
                    title="Active Liabilities Table",
                    content=rx.box(
                        rx.vstack(
                            # Table Header
                            rx.grid(
                                rx.hstack(rx.text("Account", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                rx.hstack(rx.text("Type", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                rx.hstack(rx.text("APR", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                rx.hstack(rx.text("Balance", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                rx.hstack(rx.text("Min Payment", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                rx.hstack(rx.text("Due Date", font_size="11px", font_weight="600", color="#9CA3AF"), rx.icon("chevrons-up-down", size=12, color="#9CA3AF")),
                                grid_template_columns="1.5fr 1fr 0.8fr 1.2fr 1fr 1fr",
                                width="100%",
                                min_width="700px",
                                padding_bottom="8px",
                                border_bottom="1px solid #E5E7EB",
                            ),
                            # Rows
                            liability_row("Chase Sapphire", "Credit Card", "24.9%", "$4,250", "$125.00", "Jun 28"),
                            liability_row("Auto Loan", "Installment", "5.4%", "$18,500", "$350.00", "Jul 05"),
                            liability_row("Mortgage", "Mortgage", "3.2%", "$345,000", "$1,850.00", "Jul 01"),
                            liability_row("Student Loan", "Installment", "4.5%", "$12,000", "$180.00", "Jul 15"),
                            spacing="0",
                            width="100%",
                        ),
                    overflow_x="auto",
                    width="100%",
                ),
            ),
                
                # Credit Utilization & Score
                chart_card(
                    title="Credit Utilization & Score",
                    content=rx.grid(
                        # Gauge
                        rx.box(
                            credit_score_gauge_svg(),
                            width="100%",
                            height="120px",
                            min_height="120px",
                            max_height="150px",
                            overflow="hidden",
                            display="flex",
                            justify_content="center",
                            align_items="center",
                        ),
                        # Utilization Bars
                        rx.vstack(
                            rx.hstack(
                                rx.text("Per Card", font_size="12px", font_weight="600", color="#374151"),
                                rx.spacer(),
                                rx.text("Utilization", font_size="12px", font_weight="600", color="#374151"),
                                width="100%",
                            ),
                            utilization_row("Chase Sapphire", 50, "high"),
                            utilization_row("Amex Gold", 20, "medium"),
                            utilization_row("Citi Double", 15, "low"),
                            utilization_row("Discover It", 10, "low"),
                            spacing="3",
                            width="100%",
                        ),
                        columns="2",
                        spacing="4",
                        width="100%",
                    ),
                ),
                
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="1.5fr 1fr"
                ),
                spacing="6",
                width="100%",
            ),
            
            spacing="8",
            width="100%",
        ),
        padding="32px",
        width="100%",
        height="100%",
        background="#F9FAFB",
    )
