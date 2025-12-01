"""
Cash Flow & Budgeting Page - Ruthlessly Accurate & Premium
"""

import reflex as rx
from app.ui.ui_components import chart_card, time_range_picker
from backend.domain.contracts import TimeRangePreset, ForecastMethod

# --- PREMIUM SVG CHART COMPONENTS ---

def net_cash_flow_svg() -> rx.Component:
    """Smooth Area Chart for Net Cash Flow"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 120 50" preserveAspectRatio="none" style="overflow: visible;">
            <defs>
                <linearGradient id="net-flow-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#4B7F64" stop-opacity="0.4"/>
                    <stop offset="100%" stop-color="#4B7F64" stop-opacity="0"/>
                </linearGradient>
            </defs>
            <path d="M0,40 C20,35 40,45 60,25 C80,5 100,15 120,5 V50 H0 Z" fill="url(#net-flow-grad)" />
            <path d="M0,40 C20,35 40,45 60,25 C80,5 100,15 120,5" fill="none" stroke="#4B7F64" stroke-width="2.5" stroke-linecap="round" />
            <circle cx="120" cy="5" r="3" fill="white" stroke="#4B7F64" stroke-width="2" />
        </svg>
        """
    )

def income_bar_chart_svg() -> rx.Component:
    """Bar Chart for Income"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 120 50" preserveAspectRatio="xMidYMid meet">
            <rect x="10" y="25" width="12" height="25" rx="2" fill="#88C9A1" />
            <rect x="35" y="15" width="12" height="35" rx="2" fill="#88C9A1" />
            <rect x="60" y="30" width="12" height="20" rx="2" fill="#88C9A1" />
            <rect x="85" y="10" width="12" height="40" rx="2" fill="#5FAD81" />
            <rect x="110" y="20" width="12" height="30" rx="2" fill="#88C9A1" />
        </svg>
        """
    )

def expense_bar_chart_svg() -> rx.Component:
    """Bar Chart for Expenses (Red/Orange)"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 120 50" preserveAspectRatio="xMidYMid meet">
            <rect x="10" y="30" width="12" height="20" rx="2" fill="#FCA5A5" />
            <rect x="35" y="10" width="12" height="40" rx="2" fill="#EF4444" />
            <rect x="60" y="25" width="12" height="25" rx="2" fill="#FCA5A5" />
            <rect x="85" y="35" width="12" height="15" rx="2" fill="#FCA5A5" />
            <rect x="110" y="20" width="12" height="30" rx="2" fill="#FCA5A5" />
        </svg>
        """
    )

def main_forecast_chart_svg(forecast_method: ForecastMethod = ForecastMethod.LINEAR) -> rx.Component:
    """Complex Forecast Chart with Annotations"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 800 300" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="forecast-income-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#88C9A1" stop-opacity="0.3"/>
                    <stop offset="100%" stop-color="#88C9A1" stop-opacity="0"/>
                </linearGradient>
                <filter id="annotation-shadow" x="-20%" y="-20%" width="140%" height="140%">
                    <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="rgba(0,0,0,0.1)"/>
                </filter>
            </defs>
            
            <!-- Grid Lines -->
            <line x1="0" y1="50" x2="800" y2="50" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="125" x2="800" y2="125" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="200" x2="800" y2="200" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="275" x2="800" y2="275" stroke="#F3F4F6" stroke-width="1" />
            
            <!-- Labels Y -->
            <text x="-10" y="50" text-anchor="end" font-size="10" fill="#9CA3AF">$150,000</text>
            <text x="-10" y="125" text-anchor="end" font-size="10" fill="#9CA3AF">$100,000</text>
            <text x="-10" y="200" text-anchor="end" font-size="10" fill="#9CA3AF">$5,000</text>
            <text x="-10" y="275" text-anchor="end" font-size="10" fill="#9CA3AF">-$10,000</text>
            
            <!-- Labels X -->
            <text x="50" y="295" text-anchor="middle" font-size="11" fill="#6B7280">Jan</text>
            <text x="200" y="295" text-anchor="middle" font-size="11" fill="#6B7280">Feb</text>
            <text x="350" y="295" text-anchor="middle" font-size="11" fill="#6B7280">Mar</text>
            <text x="500" y="295" text-anchor="middle" font-size="11" fill="#6B7280">Apr</text>
            <text x="650" y="295" text-anchor="middle" font-size="11" fill="#6B7280">May</text>
            <text x="780" y="295" text-anchor="middle" font-size="11" fill="#6B7280">Jul</text>

            <!-- Income Curve (Green) -->
            <path d="M0,200 C100,180 200,150 350,200 C450,230 500,100 650,200" 
                  fill="url(#forecast-income-grad)" stroke="none" />
            <path d="M0,200 C100,180 200,150 350,200 C450,230 500,100 650,200" 
                  fill="none" stroke="#88C9A1" stroke-width="3" stroke-linecap="round" />
                  
            <!-- Forecast Income (Dotted) -->
            <path d="M650,200 C700,230 750,180 800,150" 
                  fill="none" stroke="#88C9A1" stroke-width="2" stroke-dasharray="4 4" />

            <!-- Expenses Curve (Dark Green) -->
            <path d="M0,220 C100,200 200,180 350,230 C450,250 500,150 650,230" 
                  fill="none" stroke="#4B7F64" stroke-width="3" stroke-linecap="round" />
            
            <!-- Forecast Expenses (Dotted) -->
            <path d="M650,230 C700,250 750,200 800,180" 
                  fill="none" stroke="#4B7F64" stroke-width="2" stroke-dasharray="4 4" />

            <!-- Net Flow (Dotted Black) -->
            <path d="M0,250 C100,240 200,220 350,260 C450,270 500,180 650,250" 
                  fill="none" stroke="#374151" stroke-width="2" stroke-dasharray="2 2" opacity="0.6" />
            
            <!-- Forecast Line Vertical -->
            <line x1="650" y1="50" x2="650" y2="280" stroke="#9CA3AF" stroke-width="1" stroke-dasharray="4 4" />

            <!-- Annotations -->
            <!-- Bonus -->
            <g transform="translate(350, 190)">
                <circle cx="0" cy="10" r="4" fill="#FBBF24" />
                <text x="10" y="14" font-size="11" font-weight="600" fill="#111827">Bonus Received (Apr)</text>
                <line x1="0" y1="10" x2="0" y2="30" stroke="#FBBF24" stroke-width="1" />
            </g>
            
            <!-- Tax Bill -->
            <g transform="translate(500, 110)">
                <rect x="-4" y="-4" width="8" height="8" fill="#EF4444" rx="1" />
                <text x="10" y="2" font-size="11" font-weight="600" fill="#111827">Tax Bill (May)</text>
                <line x1="0" y1="4" x2="0" y2="40" stroke="#EF4444" stroke-width="1" />
            </g>
            
            <!-- Points -->
            <circle cx="200" cy="150" r="4" fill="white" stroke="#88C9A1" stroke-width="2" />
            <circle cx="200" cy="180" r="4" fill="white" stroke="#4B7F64" stroke-width="2" />
            
            <circle cx="650" cy="200" r="4" fill="white" stroke="#88C9A1" stroke-width="2" />
            <circle cx="650" cy="230" r="4" fill="white" stroke="#4B7F64" stroke-width="2" />
        </svg>
        """
    )

def donut_chart_svg() -> rx.Component:
    """Glowing Donut Chart for Income Breakdown"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 400 250" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <filter id="donut-glow" x="-50%" y="-50%" width="200%" height="200%">
                    <feGaussianBlur stdDeviation="10" result="blur" />
                    <feComposite in="SourceGraphic" in2="blur" operator="over" />
                </filter>
                <linearGradient id="seg1-grad" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#3A6B50" />
                    <stop offset="100%" stop-color="#4B7F64" />
                </linearGradient>
            </defs>
            
            <!-- Chart Group -->
            <g transform="translate(140, 125)">
                <!-- Glow Background -->
                <circle cx="0" cy="0" r="85" fill="none" stroke="#4B7F64" stroke-width="30" opacity="0.15" filter="url(#donut-glow)" />
                
                <!-- Segments (Calculated for 80%, 15%, 5%) -->
                <!-- Salary (80%) - Large Green -->
                <circle cx="0" cy="0" r="85" fill="none" stroke="url(#seg1-grad)" stroke-width="35" 
                        stroke-dasharray="427 534" stroke-dashoffset="0" transform="rotate(-90)" stroke-linecap="round" />
                
                <!-- Freelance (15%) - Medium Green -->
                <circle cx="0" cy="0" r="85" fill="none" stroke="#88C9A1" stroke-width="35" 
                        stroke-dasharray="80 534" stroke-dashoffset="-435" transform="rotate(-90)" stroke-linecap="round" />
                
                <!-- Investments (5%) - Light Green -->
                <circle cx="0" cy="0" r="85" fill="none" stroke="#D1FAE5" stroke-width="35" 
                        stroke-dasharray="26 534" stroke-dashoffset="-520" transform="rotate(-90)" stroke-linecap="round" />
                
                <!-- Center Text -->
                <text x="0" y="-10" text-anchor="middle" font-size="12" fill="#6B7280" font-weight="500">Total:</text>
                <text x="0" y="15" text-anchor="middle" font-size="24" fill="#111827" font-weight="700">$15,200</text>
            </g>
            
            <!-- Legend -->
            <g transform="translate(260, 80)">
                <!-- Item 1 -->
                <circle cx="5" cy="5" r="5" fill="#3A6B50" />
                <text x="15" y="9" font-size="12" fill="#374151" font-weight="600">Salary (80%) - $12,160</text>
                
                <!-- Item 2 -->
                <circle cx="5" cy="35" r="5" fill="#88C9A1" />
                <text x="15" y="39" font-size="12" fill="#374151" font-weight="600">Freelance (15%) - $2,280</text>
                
                <!-- Item 3 -->
                <circle cx="5" cy="65" r="5" fill="#D1FAE5" />
                <text x="15" y="69" font-size="12" fill="#374151" font-weight="600">Investments (5%) - $760</text>
            </g>
        </svg>
        """
    )

def stacked_bar_chart_svg() -> rx.Component:
    """Stacked Bar Chart with Glass Effect"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 500 250" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="bar-glass" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="white" stop-opacity="0.3"/>
                    <stop offset="100%" stop-color="white" stop-opacity="0"/>
                </linearGradient>
                <filter id="bar-glow">
                    <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="rgba(58, 107, 80, 0.2)"/>
                </filter>
            </defs>
            
            <!-- Legend (Right Side) -->
            <g transform="translate(400, 50)">
                <rect x="0" y="0" width="8" height="8" rx="2" fill="#D1FAE5" />
                <text x="15" y="8" font-size="11" fill="#374151">Utilities</text>
                
                <rect x="0" y="20" width="8" height="8" rx="2" fill="#A7F3D0" />
                <text x="15" y="28" font-size="11" fill="#374151">Shopping</text>
                
                <rect x="0" y="40" width="8" height="8" rx="2" fill="#6EE7B7" />
                <text x="15" y="48" font-size="11" fill="#374151">Transport</text>
                
                <rect x="0" y="60" width="8" height="8" rx="2" fill="#34D399" />
                <text x="15" y="68" font-size="11" fill="#374151">Food</text>
                
                <rect x="0" y="80" width="8" height="8" rx="2" fill="#3A6B50" />
                <text x="15" y="88" font-size="11" fill="#374151">Housing</text>
            </g>
            
            <!-- Bars Area -->
            <!-- Oct -->
            <g transform="translate(50, 0)">
                <text x="25" y="240" text-anchor="middle" font-size="12" fill="#111827" font-weight="500">Oct</text>
                <!-- Stack -->
                <rect x="0" y="150" width="50" height="70" rx="4" fill="#3A6B50" filter="url(#bar-glow)" />
                <rect x="0" y="150" width="50" height="70" rx="4" fill="url(#bar-glass)" />
                
                <rect x="0" y="120" width="50" height="28" rx="4" fill="#34D399" opacity="0.9" />
                <rect x="0" y="100" width="50" height="18" rx="4" fill="#6EE7B7" opacity="0.9" />
                <rect x="0" y="80" width="50" height="18" rx="4" fill="#A7F3D0" opacity="0.9" />
                <rect x="0" y="60" width="50" height="18" rx="4" fill="#D1FAE5" opacity="0.9" />
            </g>
            
            <!-- Nov -->
            <g transform="translate(160, 0)">
                <text x="25" y="240" text-anchor="middle" font-size="12" fill="#111827" font-weight="500">Nov</text>
                <!-- Stack -->
                <rect x="0" y="150" width="50" height="70" rx="4" fill="#3A6B50" filter="url(#bar-glow)" />
                <rect x="0" y="150" width="50" height="70" rx="4" fill="url(#bar-glass)" />
                
                <rect x="0" y="115" width="50" height="33" rx="4" fill="#34D399" opacity="0.9" />
                <rect x="0" y="95" width="50" height="18" rx="4" fill="#6EE7B7" opacity="0.9" />
                <rect x="0" y="75" width="50" height="18" rx="4" fill="#A7F3D0" opacity="0.9" />
                <rect x="0" y="55" width="50" height="18" rx="4" fill="#D1FAE5" opacity="0.9" />
            </g>
            
            <!-- Dec (Active/Highest) -->
            <g transform="translate(270, 0)">
                <text x="25" y="240" text-anchor="middle" font-size="12" fill="#111827" font-weight="500">Dec</text>
                <text x="25" y="15" text-anchor="middle" font-size="12" fill="#111827" font-weight="600">$10,700</text>
                
                <!-- Stack -->
                <rect x="0" y="150" width="50" height="70" rx="4" fill="#3A6B50" filter="url(#bar-glow)" />
                <rect x="0" y="150" width="50" height="70" rx="4" fill="url(#bar-glass)" />
                
                <rect x="0" y="110" width="50" height="38" rx="4" fill="#34D399" opacity="0.9" />
                <rect x="0" y="85" width="50" height="23" rx="4" fill="#6EE7B7" opacity="0.9" />
                <rect x="0" y="60" width="50" height="23" rx="4" fill="#A7F3D0" opacity="0.9" />
                <rect x="0" y="30" width="50" height="28" rx="4" fill="#D1FAE5" opacity="0.9" />
            </g>
            
            <text x="250" y="270" text-anchor="middle" font-size="12" fill="#059669" font-weight="600">Avg Monthly Spend: $9,800</text>
        </svg>
        """
    )

# --- UI COMPONENTS ---

def cash_flow_card(title, value, sub_text, chart_component, bg_color="#3A6B50"):
    """Top row cards for Cash Flow page"""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color="white", font_size="14px", font_weight="500", opacity=0.9),
                rx.icon("ellipsis", color="white", size=18, opacity=0.8, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.hstack(
                rx.vstack(
                    rx.text(value, color="white", font_size="32px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                    rx.text(sub_text, color="rgba(255,255,255,0.8)", font_size="12px", font_weight="500"),
                    spacing="1",
                    align="start",
                ),
                rx.box(
                    chart_component,
                    height="50px",
                    width="100px",
                ),
                justify="between",
                width="100%",
                align="end",
            ),
            spacing="5",
            width="100%",
            height="100%",
        ),
        background=bg_color,
        border_radius="16px",
        padding="24px",
        height="160px",
        box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
        transition="transform 0.2s ease",
        _hover={"transform": "translateY(-2px)"},
    )

def budget_row(category, budgeted, actual, status, safe_spend, percent):
    """Row for Budget vs Actual table"""
    status_bg = "#DCFCE7" if status == "On Track" else "#FEE2E2"
    status_color = "#166534" if status == "On Track" else "#991B1B"
    
    return rx.grid(
        rx.text(category, font_weight="500", color="#374151", font_size="13px"),
        rx.text(budgeted, color="#6B7280", font_size="13px"),
        rx.text(actual, font_weight="600", color="#111827", font_size="13px"),
        rx.box(
            rx.text(status, font_size="11px", font_weight="600", color=status_color),
            bg=status_bg, padding="2px 8px", border_radius="6px", width="fit-content"
        ),
        rx.text(safe_spend, color="#6B7280", font_size="13px"),
        rx.hstack(
            rx.box(
                rx.box(width=f"{percent}%", height="100%", bg="#4B7F64" if percent > 50 else "#EF4444", border_radius="4px"),
                width="60px", height="6px", bg="#F3F4F6", border_radius="4px"
            ),
            rx.text(f"{percent}%", font_size="11px", color="#6B7280"),
            align="center",
            spacing="2",
        ),
        grid_template_columns="1.5fr 1fr 1fr 1.2fr 1.2fr 1.5fr",
        width="100%",
        min_width="700px",
        align_items="center",
        padding_y="12px",
        border_bottom="1px solid #F3F4F6",
    )

def event_item(date, title, status, amount, type="expense"):
    """Upcoming event item"""
    amount_color = "#EF4444" if type == "expense" else "#059669"
    icon = "arrow-right" if type == "expense" else "arrow-left"
    
    return rx.hstack(
        rx.icon(icon, size=16, color=amount_color),
        rx.vstack(
            rx.text(f"{date}: {title}", font_size="13px", font_weight="600", color="#111827"),
            rx.text(f"Status: {status}", font_size="11px", color="#6B7280"),
            spacing="0",
            align="start",
        ),
        rx.spacer(),
        rx.vstack(
            rx.text(amount, font_size="13px", font_weight="600", color=amount_color),
            rx.text(status, font_size="11px", color="#6B7280"),
            spacing="0",
            align="end",
        ),
        width="100%",
        padding_y="10px",
        border_bottom="1px solid #F9FAFB",
    )

def cash_flow_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header
            rx.heading("Cash Flow & Budgeting", font_size="26px", font_weight="700", color="#111827", letter_spacing="-0.02em", margin_bottom="24px"),
            
            # Top Cards
            rx.grid(
                cash_flow_card(
                    "Net Cash Flow (This Month)", 
                    "+$4,500", 
                    "↑ $20 vs Last Month (Savings Rate: 29%)",
                    net_cash_flow_svg(),
                    bg_color="linear-gradient(145deg, #4B7F64 0%, #356149 100%)"
                ),
                cash_flow_card(
                    "Total Income (This Month)", 
                    "$15,200", 
                    "Fixed: $12k | Variable: $3.2k (↑ 5% MoM)",
                    income_bar_chart_svg(),
                    bg_color="#3A6B50"
                ),
                cash_flow_card(
                    "Total Expenses (This Month)", 
                    "$10,700", 
                    "Highest increase: Dining (+15% vs Avg)",
                    expense_bar_chart_svg(),
                    bg_color="#3A6B50"
                ),
                columns=rx.breakpoints(initial="1", md="2", xl="3"),
                spacing="6",
                width="100%",
            ),
            
            # Main Chart Section
            # Main Chart Section
            chart_card(
                title="Cash Flow Analysis & Forecast",
                controls=rx.hstack(
                    rx.text("Show Forecast", font_size="12px", font_weight="500", color="#374151"),
                    rx.switch(is_checked=True, color_scheme="green", size="1"),
                    rx.divider(orientation="vertical", height="20px"),
                    time_range_picker([TimeRangePreset.LAST_YEAR, TimeRangePreset.YTD], selected=TimeRangePreset.LAST_YEAR),
                    spacing="3",
                    align="center",
                ),
                content=rx.box(
                    main_forecast_chart_svg(forecast_method=ForecastMethod.LINEAR),
                    width="100%",
                    height="100%",
                    min_height="260px",
                    overflow="hidden",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                footer=rx.hstack(
                    rx.hstack(rx.box(width="10px", height="10px", bg="#88C9A1", border_radius="2px"), rx.text("Income", font_size="11px", color="#6B7280")),
                    rx.hstack(rx.box(width="10px", height="10px", bg="#4B7F64", border_radius="2px"), rx.text("Expenses", font_size="11px", color="#6B7280")),
                    rx.hstack(rx.box(width="10px", height="2px", bg="#374151", border_radius="2px"), rx.text("Net Flow", font_size="11px", color="#6B7280")),
                    rx.spacer(),
                    rx.text(f"Forecast Method: {ForecastMethod.LINEAR} (Confidence: 85%)", font_size="10px", color="#9CA3AF", font_style="italic"),
                    spacing="4",
                    width="100%",
                    align="center",
                    flex_wrap="wrap",
                ),
                min_height="360px",
                chart_height="260px",
            ),
            
            # Bottom Row
            rx.grid(
                # Budget vs Actual Spend
                # Formula: projectedEom = actual + (avgDailySpendLastN * remainingDays)
                # Formula: dailySafeSpend = max(0, (budget - actual) / remainingDays)
                # Formula: remainingPct = (budget - projectedEom) / budget
                chart_card(
                    title="Budget vs Actual Spend (Dec 2024)",
                    content=rx.box(
                        rx.vstack(
                            # Table Header
                            rx.grid(
                                rx.text("Category", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Budgeted", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Actual", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Projected EOM", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Daily Safe Spend", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Remaining", font_size="11px", font_weight="600", color="#9CA3AF"),
                                grid_template_columns="1.5fr 1fr 1fr 1.2fr 1.2fr 1.5fr",
                                width="100%",
                                padding_bottom="8px",
                                border_bottom="1px solid #E5E7EB",
                                min_width="700px",
                            ),
                            # Rows
                            rx.vstack(
                                budget_row("Housing", "$25,000", "$15,200", "On Track", "Safe: $0/day", 100),
                                budget_row("Food", "$950", "$3,200", "Over by $200", "Safe: $0/day", 46),
                                budget_row("Transport", "$450", "$450", "Over by $200", "Safe: $0/day", 49),
                                budget_row("Utilities", "$300", "$300", "On Track", "Safe: $0/day", 27),
                                spacing="0",
                                width="100%",
                                min_width="700px",
                            ),
                            spacing="0",
                            width="100%",
                        ),
                        overflow_x="auto",
                        width="100%",
                    ),
                    chart_height="100%",
                ),
                
                # Upcoming Events
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text("Upcoming Cash Flow Events", font_weight="600", font_size="16px", color="#111827"),
                            rx.icon("ellipsis", size=18, color="#9CA3AF"),
                            justify="between",
                            width="100%",
                            margin_bottom="12px",
                        ),
                        rx.text("(Next 30 Days)", font_size="12px", color="#6B7280", margin_top="-12px", margin_bottom="12px"),
                        
                        event_item("Jun 28", "Rent Payment", "Scheduled", "-$2,500", "expense"),
                        event_item("Jun 30", "Salary Deposit", "Expected", "+$6,200", "income"),
                        event_item("Jul 05", "Car Insurance", "Due soon", "-$180", "expense"),
                        
                        rx.divider(margin_y="12px"),
                        
                        rx.hstack(
                            rx.text("Net Projected Change:", font_size="13px", font_weight="600", color="#374151"),
                            rx.spacer(),
                            rx.text("+$3,520", font_size="14px", font_weight="700", color="#059669"),
                            width="100%",
                        ),
                        
                        spacing="2",
                        width="100%",
                    ),
                    bg="white",
                    padding="24px",
                    border_radius="20px",
                    border="1px solid #F3F4F6",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
                    height="100%",
                    min_height="300px",
                ),
                
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="2fr 1fr"
                ),
                spacing="6",
                width="100%",
            ),
            
            # Income & Spending Analysis Header
            rx.text("Income & Spending Analysis", font_size="18px", font_weight="600", color="#111827", margin_top="12px"),
            
            # Analysis Row
            rx.grid(
                # Donut Chart
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text("Income Source Breakdown (Dec 2024)", font_weight="600", font_size="16px", color="#111827"),
                            rx.icon("ellipsis", size=18, color="#9CA3AF"),
                            justify="between",
                            width="100%",
                        ),
                        rx.box(
                            donut_chart_svg(),
                            width="100%",
                            height="250px",
                            min_height="200px",
                            max_height="300px",
                            overflow="hidden",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        spacing="4",
                        width="100%",
                    ),
                    bg="white",
                    padding="24px",
                    border_radius="20px",
                    border="1px solid #F3F4F6",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
                    height="100%",
                    overflow="hidden",
                ),
                
                # Stacked Bar Chart
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text("Spending Trends by Category (Past 3 Months)", font_weight="600", font_size="16px", color="#111827"),
                            rx.icon("ellipsis", size=18, color="#9CA3AF"),
                            justify="between",
                            width="100%",
                        ),
                        rx.box(
                            stacked_bar_chart_svg(),
                            width="100%",
                            height="250px",
                            min_height="200px",
                            max_height="300px",
                            overflow="hidden",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        spacing="4",
                        width="100%",
                    ),
                    bg="white",
                    padding="24px",
                    border_radius="20px",
                    border="1px solid #F3F4F6",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
                    height="100%",
                    overflow="hidden",
                ),
                
                columns=rx.breakpoints(initial="1", lg="2"),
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
