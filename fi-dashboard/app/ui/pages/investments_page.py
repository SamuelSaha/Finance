"""
Investment Portfolio Page - Ruthlessly Accurate & Premium
"""

import reflex as rx
from app.ui.ui_components import chart_card, time_range_picker, metric_card
from backend.domain.contracts import TimeRangePreset

# --- PREMIUM SVG CHART COMPONENTS ---

def portfolio_mini_chart_svg() -> rx.Component:
    """Mini Area Chart for Top Card"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 100 40" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="mini-growth-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#4B7F64" stop-opacity="0.3"/>
                    <stop offset="100%" stop-color="#4B7F64" stop-opacity="0"/>
                </linearGradient>
            </defs>
            <path d="M0,35 C10,32 20,38 30,25 C40,28 50,15 60,18 C70,20 80,10 90,5 L100,0 V40 H0 Z" fill="url(#mini-growth-grad)" />
            <path d="M0,35 C10,32 20,38 30,25 C40,28 50,15 60,18 C70,20 80,10 90,5 L100,0" 
                  fill="none" stroke="#4B7F64" stroke-width="2" stroke-linecap="round" />
        </svg>
        """
    )

def main_portfolio_chart_svg(time_range: TimeRangePreset = TimeRangePreset.ALL_TIME) -> rx.Component:
    """Dual-Layer Area Chart: Net Deposits vs Market Gains"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 800 300" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="gains-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#4B7F64" stop-opacity="0.6"/>
                    <stop offset="100%" stop-color="#4B7F64" stop-opacity="0.1"/>
                </linearGradient>
                <linearGradient id="deposits-grad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#2C523D" stop-opacity="0.8"/>
                    <stop offset="100%" stop-color="#2C523D" stop-opacity="0.4"/>
                </linearGradient>
                <filter id="chart-glow">
                    <feDropShadow dx="0" dy="-2" stdDeviation="4" flood-color="rgba(75, 127, 100, 0.4)"/>
                </filter>
            </defs>
            
            <!-- Grid Lines -->
            <line x1="0" y1="50" x2="800" y2="50" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="125" x2="800" y2="125" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="200" x2="800" y2="200" stroke="#F3F4F6" stroke-width="1" />
            <line x1="0" y1="275" x2="800" y2="275" stroke="#F3F4F6" stroke-width="1" />
            
            <!-- Y Axis Labels -->
            <text x="-10" y="50" text-anchor="end" font-size="10" fill="#9CA3AF">$200,000</text>
            <text x="-10" y="125" text-anchor="end" font-size="10" fill="#9CA3AF">$100,000</text>
            <text x="-10" y="200" text-anchor="end" font-size="10" fill="#9CA3AF">$50,000</text>
            <text x="-10" y="275" text-anchor="end" font-size="10" fill="#9CA3AF">$0</text>
            
            <!-- Layer 1: Net Deposits (Darker, Bottom) -->
            <path d="M0,280 L100,270 L200,265 L300,250 L400,240 L500,230 L600,220 L700,210 L800,200 V300 H0 Z" 
                  fill="url(#deposits-grad)" />
            <path d="M0,280 L100,270 L200,265 L300,250 L400,240 L500,230 L600,220 L700,210 L800,200" 
                  fill="none" stroke="#2C523D" stroke-width="2" />

            <!-- Layer 2: Total Value (Lighter, Top) -->
            <path d="M0,280 C100,275 150,260 250,240 C350,220 400,230 500,180 C600,130 650,160 750,100 L800,80 V300 H0 Z" 
                  fill="url(#gains-grad)" />
            <path d="M0,280 C100,275 150,260 250,240 C350,220 400,230 500,180 C600,130 650,160 750,100 L800,80" 
                  fill="none" stroke="#88C9A1" stroke-width="3" stroke-linecap="round" filter="url(#chart-glow)" />
                  
            <!-- Legend (Custom HTML Overlay simulation) -->
            <g transform="translate(350, 280)">
                <rect x="0" y="0" width="10" height="10" rx="3" fill="#2C523D" />
                <text x="15" y="9" font-size="12" fill="#374151" font-weight="500">Net Deposits</text>
                
                <rect x="100" y="0" width="10" height="10" rx="3" fill="#4B7F64" />
                <text x="115" y="9" font-size="12" fill="#374151" font-weight="500">Market Gains</text>
            </g>
        </svg>
        """
    )

def sparkline_svg(color="#10B981") -> rx.Component:
    """Mini Sparkline for Table"""
    return rx.html(
        f"""
        <svg width="60" height="20" viewBox="0 0 60 20" preserveAspectRatio="xMidYMid meet">
            <path d="M0,15 C10,10 20,18 30,8 C40,12 50,5 60,2" 
                  fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" />
        </svg>
        """
    )

def investment_treemap_svg() -> rx.Component:
    """Investment Allocation Treemap"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid meet">
            <!-- Stocks (60%) -->
            <rect x="0" y="0" width="260" height="300" rx="8" fill="#3A6B50" />
            <text x="12" y="24" fill="white" font-family="sans-serif" font-size="13" font-weight="700">Stocks</text>
            <text x="12" y="42" fill="rgba(255,255,255,0.7)" font-family="sans-serif" font-size="11">(60%)</text>
            
            <!-- Bonds (20%) -->
            <rect x="268" y="0" width="132" height="140" rx="8" fill="#5FAD81" />
            <text x="280" y="24" fill="white" font-family="sans-serif" font-size="13" font-weight="700">Bonds</text>
            <text x="280" y="42" fill="rgba(255,255,255,0.7)" font-family="sans-serif" font-size="11">(20%)</text>
            
            <!-- Real Estate (15%) -->
            <rect x="268" y="148" width="132" height="105" rx="8" fill="#88C9A1" />
            <text x="280" y="172" fill="white" font-family="sans-serif" font-size="12" font-weight="700">Real Estate</text>
            <text x="280" y="188" fill="rgba(255,255,255,0.7)" font-family="sans-serif" font-size="11">(15%)</text>
            
            <!-- Crypto (5%) -->
            <rect x="268" y="261" width="132" height="39" rx="8" fill="#D1FAE5" />
            <text x="280" y="285" fill="#1F2937" font-family="sans-serif" font-size="11" font-weight="700">Crypto (5%)</text>
        </svg>
        """
    )

# --- UI COMPONENTS ---

def investment_card(title, value, sub_text, chart_component=None):
    """Top row cards for Investment page"""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color="#374151", font_size="14px", font_weight="500"),
                rx.icon("ellipsis", color="#9CA3AF", size=18, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.hstack(
                rx.vstack(
                    rx.text(value, color="#111827", font_size="28px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                    rx.text(sub_text, color="#059669", font_size="13px", font_weight="600"),
                    spacing="1",
                    align="start",
                ),
                rx.box(
                    chart_component if chart_component else rx.box(),
                    height="40px",
                    width="80px",
                ),
                justify="between",
                width="100%",
                align="end",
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
        height="150px",
    )

def holdings_row(asset, price, shares, value, gain, gain_percent):
    """Row for Top Holdings Table"""
    return rx.grid(
        rx.text(asset, font_weight="600", color="#111827", font_size="13px"),
        rx.text(price, color="#6B7280", font_size="13px"),
        rx.text(shares, color="#6B7280", font_size="13px"),
        rx.text(value, font_weight="600", color="#111827", font_size="13px"),
        rx.hstack(
            sparkline_svg(),
            rx.text(f"{gain} ({gain_percent})", font_size="13px", font_weight="600", color="#059669"),
            align="center",
            spacing="2",
            justify="end",
        ),
        grid_template_columns="1.5fr 1fr 1fr 1.2fr 1.5fr",
        width="100%",
        min_width="700px",
        align_items="center",
        padding_y="12px",
        border_bottom="1px solid #F9FAFB",
    )

def investments_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header
            rx.heading("Investment Portfolio", font_size="26px", font_weight="700", color="#111827", letter_spacing="-0.02em", margin_bottom="24px"),
            
            # Top Cards
            rx.grid(
                investment_card(
                    "Total Portfolio Value", 
                    "$145,250", 
                    "+$850 today",
                    portfolio_mini_chart_svg()
                ),
                investment_card(
                    "Today's Gain/Loss", 
                    "+$850.25", 
                    "+0.59%",
                ),
                investment_card(
                    "Total Return (All-Time)", 
                    "+$45,200", 
                    "+45.2%",
                ),
                columns=rx.breakpoints(initial="1", md="2", xl="3"),
                spacing="6",
                width="100%",
            ),
            
            # Main Chart Section
            chart_card(
                title="Portfolio Performance",
                controls=rx.hstack(
                    rx.text("Time Range:", font_size="12px", font_weight="500", color="#374151"),
                    time_range_picker(
                        [TimeRangePreset.LAST_30_DAYS, TimeRangePreset.LAST_YEAR, TimeRangePreset.ALL_TIME],
                        selected=TimeRangePreset.ALL_TIME
                    ),
                    spacing="4",
                    align="center",
                ),
                content=rx.box(
                    main_portfolio_chart_svg(time_range=TimeRangePreset.ALL_TIME),
                    width="100%",
                    height="100%",
                    min_height="260px",
                    overflow="hidden",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                footer=rx.text("Stacked Area: Dark Green = Net Deposits, Light Green = Market Gains. Logic: Value(t) = NetDeposits(t) + MarketGains(t)", font_size="11px", color="#6B7280", margin_top="8px", width="100%", text_align="center"),
                min_height="360px",
                chart_height="260px",
            ),
            
            # Bottom Row
            rx.grid(
                # Portfolio Allocation
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text("Portfolio Allocation", font_weight="600", font_size="16px", color="#111827"),
                            rx.icon("ellipsis", size=18, color="#9CA3AF"),
                            justify="between",
                            width="100%",
                        ),
                        rx.box(
                            investment_treemap_svg(),
                            width="100%",
                            height="100%",
                            min_height="250px",
                            max_height="350px",
                            overflow="hidden",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        spacing="4",
                        width="100%",
                        height="100%",
                    ),
                    bg="white",
                    padding="24px",
                    border_radius="20px",
                    border="1px solid #F3F4F6",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
                    height="100%",
                ),

                # Top Holdings
                # Schema: Holding(asset_id, ticker, name, quantity, price, value, daily_pnl, daily_pnl_pct, cost_basis, currency='USD')
                chart_card(
                    title="Top Holdings & Performance",
                    content=rx.box(
                        rx.vstack(
                            # Table Header
                            rx.grid(
                                rx.text("Asset", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Price", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Shares", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Value", font_size="11px", font_weight="600", color="#9CA3AF"),
                                rx.text("Today's Gain", font_size="11px", font_weight="600", color="#9CA3AF", text_align="right"),
                                grid_template_columns="1.5fr 1fr 1fr 1.2fr 1.5fr",
                                width="100%",
                                min_width="700px",
                                padding_bottom="8px",
                                border_bottom="1px solid #E5E7EB",
                            ),
                            # Rows
                            holdings_row("Stocks (VTI)", "$270.50", "5,000", "$145,250", "+$850.25", "+0.59%"),
                            holdings_row("Bonds (BND)", "$72.00", "20,000", "$60,200", "+$120.00", "+0.20%"),
                            holdings_row("Real Estate", "$15.00", "3,000", "$12,300", "+$450.00", "+15.2%"),
                            holdings_row("Crypto (BTC)", "$65,000", "0.85", "$57,500", "+$2,100", "+5.2%"),
                            holdings_row("Cash (USD)", "$1.00", "30,000", "$30,000", "$0.00", "0.0%"),
                            spacing="0",
                            width="100%",
                        ),
                        overflow_x="auto",
                        width="100%",
                    ),
                    chart_height="100%",
                ),
                
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="1fr 2fr"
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
