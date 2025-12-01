"""
Dashboard Page - 10x Premium UI Refinement
"""

import reflex as rx
from app.ui.ui_components import chart_card

# --- PREMIUM SVG CHART COMPONENTS ---

def smooth_line_chart_svg(color="#A5D6BD", fill_gradient=False) -> rx.Component:
    """Premium Smooth Bezier Line Chart"""
    # Path data for a smooth curve
    path_d = "M0,30 C20,30 30,20 50,25 C70,30 80,10 100,5"
    
    fill_content = ""
    if fill_gradient:
        fill_content = f"""
        <defs>
            <linearGradient id="glow-{color}" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="{color}" stop-opacity="0.3"/>
                <stop offset="100%" stop-color="{color}" stop-opacity="0"/>
            </linearGradient>
        </defs>
        <path d="{path_d} V40 H0 Z" fill="url(#glow-{color})" stroke="none" />
        """

    return rx.html(
        f"""
        <svg width="100%" height="100%" viewBox="0 0 100 40" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            {fill_content}
            <path d="{path_d}" 
                  fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" 
                  filter="drop-shadow(0px 2px 3px rgba(0,0,0,0.1))"/>
            <circle cx="100" cy="5" r="3.5" fill="white" stroke="{color}" stroke-width="1.5" />
        </svg>
        """
    )

def premium_circular_gauge(percentage=28) -> rx.Component:
    """Premium Circular Gauge with Glow"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="gauge-gradient" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="rgba(255,255,255,0.4)" />
                    <stop offset="100%" stop-color="#ffffff" />
                </linearGradient>
                <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                    <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
                    <feMerge>
                        <feMergeNode in="coloredBlur"/>
                        <feMergeNode in="SourceGraphic"/>
                    </feMerge>
                </filter>
            </defs>
            <!-- Background Track -->
            <path d="M20,80 A45,45 0 1,1 80,80" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="6" stroke-linecap="round" />
            <!-- Progress -->
            <path d="M20,80 A45,45 0 1,1 80,55" fill="none" stroke="url(#gauge-gradient)" stroke-width="6" stroke-linecap="round" filter="url(#glow)" />
            
            <!-- Indicator Dot -->
            <circle cx="80" cy="55" r="4" fill="white" filter="drop-shadow(0 0 4px rgba(255,255,255,0.8))" />
        </svg>
        """
    )

def premium_area_chart_svg() -> rx.Component:
    """High-Fidelity Area Chart with Tooltip"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 800 300" preserveAspectRatio="xMidYMid meet" style="overflow: visible;">
            <defs>
                <linearGradient id="grad-expenses" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#A5D6BD" stop-opacity="0.4"/>
                    <stop offset="100%" stop-color="#A5D6BD" stop-opacity="0.05"/>
                </linearGradient>
                <linearGradient id="grad-income" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#4B7F64" stop-opacity="0.4"/>
                    <stop offset="100%" stop-color="#4B7F64" stop-opacity="0.05"/>
                </linearGradient>
                <filter id="tooltip-shadow" x="-20%" y="-20%" width="140%" height="140%">
                    <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="rgba(0,0,0,0.15)"/>
                </filter>
            </defs>
            
            <!-- Grid Lines (Subtle) -->
            <line x1="0" y1="50" x2="800" y2="50" stroke="#F3F4F6" stroke-width="1" stroke-dasharray="4 4" />
            <line x1="0" y1="125" x2="800" y2="125" stroke="#F3F4F6" stroke-width="1" stroke-dasharray="4 4" />
            <line x1="0" y1="200" x2="800" y2="200" stroke="#F3F4F6" stroke-width="1" stroke-dasharray="4 4" />
            
            <!-- Expenses Curve (Smooth Bezier) -->
            <path d="M0,200 C150,190 250,230 400,180 C550,130 650,160 800,120 V300 H0 Z" 
                  fill="url(#grad-expenses)" />
            <path d="M0,200 C150,190 250,230 400,180 C550,130 650,160 800,120" 
                  fill="none" stroke="#A5D6BD" stroke-width="3" stroke-linecap="round" />

            <!-- Income Curve (Smooth Bezier) -->
            <path d="M0,150 C150,130 250,170 400,120 C550,70 650,90 800,40 V300 H0 Z" 
                  fill="url(#grad-income)" />
            <path d="M0,150 C150,130 250,170 400,120 C550,70 650,90 800,40" 
                  fill="none" stroke="#4B7F64" stroke-width="3" stroke-linecap="round" />
                  
            <!-- Active State / Tooltip Line -->
            <line x1="600" y1="0" x2="600" y2="300" stroke="#E5E7EB" stroke-width="1" stroke-dasharray="4 4" />
            
            <!-- Points -->
            <circle cx="600" cy="106" r="5" fill="#4B7F64" stroke="white" stroke-width="2.5" />
            <circle cx="600" cy="146" r="5" fill="#A5D6BD" stroke="white" stroke-width="2.5" />
            
            <!-- Tooltip Box (Simulated HTML Overlay in SVG) -->
            <g transform="translate(615, 60)" filter="url(#tooltip-shadow)">
                <rect x="0" y="0" width="160" height="80" rx="8" fill="#1F2937" />
                <text x="12" y="20" fill="#9CA3AF" font-family="sans-serif" font-size="11" font-weight="600">Apr 2024</text>
                
                <rect x="12" y="32" width="8" height="8" rx="2" fill="#4B7F64" />
                <text x="26" y="40" fill="white" font-family="sans-serif" font-size="11">Gross Income: $16,500</text>
                
                <rect x="12" y="52" width="8" height="8" rx="2" fill="#A5D6BD" />
                <text x="26" y="60" fill="white" font-family="sans-serif" font-size="11">Total Expenses: $12,791</text>
            </g>
        </svg>
        """
    )

def premium_treemap_svg() -> rx.Component:
    """Treemap with rounded internal blocks"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid meet">
            <defs>
                <filter id="inner-shadow">
                    <feOffset dx="0" dy="1" />
                    <feGaussianBlur stdDeviation="1" result="offset-blur" />
                    <feComposite operator="out" in="SourceGraphic" in2="offset-blur" result="inverse" />
                    <feFlood flood-color="black" flood-opacity="0.1" result="color" />
                    <feComposite operator="in" in="color" in2="inverse" result="shadow" />
                    <feComposite operator="over" in="shadow" in2="SourceGraphic" />
                </filter>
            </defs>
            
            <!-- Stocks -->
            <rect x="0" y="0" width="230" height="300" rx="8" fill="#3A6B50" />
            <text x="12" y="24" fill="white" font-family="sans-serif" font-size="13" font-weight="700">Stocks (54%)</text>
            <text x="12" y="42" fill="rgba(255,255,255,0.7)" font-family="sans-serif" font-size="11">$7M / MS</text>
            
            <!-- Bonds -->
            <rect x="238" y="0" width="162" height="140" rx="8" fill="#5FAD81" />
            <text x="250" y="24" fill="white" font-family="sans-serif" font-size="13" font-weight="700">Bonds (29%)</text>
            <text x="250" y="42" fill="rgba(255,255,255,0.7)" font-family="sans-serif" font-size="11">BMO</text>
            
            <!-- Real Estate -->
            <rect x="238" y="148" width="90" height="152" rx="8" fill="#4B7F64" />
            <text x="248" y="172" fill="white" font-family="sans-serif" font-size="12" font-weight="700">Real Est.</text>
            
            <!-- Crypto -->
            <rect x="336" y="148" width="64" height="152" rx="8" fill="#88C9A1" />
            <text x="344" y="172" fill="white" font-family="sans-serif" font-size="11" font-weight="700">Crypto</text>
        </svg>
        """
    )

def premium_heatmap_svg() -> rx.Component:
    """Detailed GitHub-style Heatmap"""
    return rx.html(
        """
        <svg width="100%" height="100%" viewBox="0 0 300 140" preserveAspectRatio="xMidYMid meet">
            <defs>
                <pattern id="grid" width="45" height="30" patternUnits="userSpaceOnUse">
                    <rect width="40" height="25" rx="3" fill="#3A6B50" fill-opacity="0.1"/>
                </pattern>
            </defs>
            
            <!-- We construct the grid manually for control -->
            <g transform="translate(0, 5)">
                <!-- Row 1 -->
                <rect x="0" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.1"/>
                <rect x="42" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.3"/>
                <rect x="84" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.6"/>
                <rect x="126" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.8"/>
                <rect x="168" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.2"/>
                <rect x="210" y="0" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.4"/>
                
                <!-- Row 2 -->
                <rect x="0" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.4"/>
                <rect x="42" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.7"/>
                <rect x="84" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.9"/>
                <rect x="126" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.3"/>
                <rect x="168" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.5"/>
                <rect x="210" y="28" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.2"/>
                
                <!-- Row 3 -->
                <rect x="0" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.2"/>
                <rect x="42" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.5"/>
                <rect x="84" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.8"/>
                <rect x="126" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.1"/>
                <rect x="168" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.6"/>
                <rect x="210" y="56" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.4"/>
                
                <!-- Row 4 -->
                <rect x="0" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.5"/>
                <rect x="42" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.2"/>
                <rect x="84" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.9"/>
                <rect x="126" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.4"/>
                <rect x="168" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.3"/>
                <rect x="210" y="84" width="38" height="24" rx="3" fill="#3A6B50" opacity="0.7"/>
            </g>
            
            <!-- Legend Scale -->
            <rect x="265" y="5" width="8" height="103" rx="4" fill="url(#heat-gradient)" />
            <defs>
                <linearGradient id="heat-gradient" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="#3A6B50" stop-opacity="1" />
                    <stop offset="100%" stop-color="#3A6B50" stop-opacity="0.1" />
                </linearGradient>
            </defs>
            
            <text x="280" y="15" fill="#6B7280" font-family="sans-serif" font-size="9">300</text>
            <text x="280" y="60" fill="#6B7280" font-family="sans-serif" font-size="9">200</text>
            <text x="280" y="105" fill="#6B7280" font-family="sans-serif" font-size="9">100</text>
        </svg>
        """
    )

# --- UI COMPONENTS ---

def premium_top_card(title, value, subtitle, chart_content):
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color="white", font_size="14px", font_weight="500", opacity=0.95, letter_spacing="0.01em"),
                rx.icon("ellipsis", color="white", size=18, opacity=0.8, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.hstack(
                rx.vstack(
                    rx.text(value, color="white", font_size="32px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                    rx.text(subtitle, color="rgba(255,255,255,0.8)", font_size="13px", font_weight="500"),
                    spacing="1",
                    align="start",
                ),
                rx.box(
                    chart_content,
                    height="80px",
                    width="160px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                justify="between",
                width="100%",
                align="end",
            ),
            spacing="5",
            width="100%",
            height="100%",
        ),
        # Premium Gradient & Border
        background="linear-gradient(145deg, #4B7F64 0%, #356149 100%)",
        border="1px solid rgba(255,255,255,0.1)",
        border_radius="20px",
        padding="24px",
        height="180px",
        box_shadow="0 10px 25px -5px rgba(58, 107, 80, 0.3), 0 8px 10px -6px rgba(58, 107, 80, 0.1)",
        transition="transform 0.2s ease, box-shadow 0.2s ease",
        _hover={
            "transform": "translateY(-2px)",
            "box_shadow": "0 20px 25px -5px rgba(58, 107, 80, 0.4), 0 10px 10px -5px rgba(58, 107, 80, 0.2)",
        },
    )

def dashboard_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header
            rx.hstack(
                rx.heading("Hello, Sam – Financial Overview", font_size="26px", font_weight="700", color="#111827", letter_spacing="-0.02em"),
                rx.button(
                    "Advanced filters",
                    rx.icon("filter", size=14, margin_left="6px"),
                    variant="outline",
                    size="2",
                    color="#374151",
                    border_color="#E5E7EB",
                    bg="white",
                    border_radius="10px",
                    font_weight="500",
                    box_shadow="0 1px 2px rgba(0,0,0,0.05)",
                    _hover={"bg": "#F9FAFB", "border_color": "#D1D5DB"},
                ),
                justify="between",
                width="100%",
                margin_bottom="28px",
            ),
            
            # Top Cards Row
            rx.grid(
                premium_top_card(
                    "Real-Time Net Worth", 
                    "$15,784.23", 
                    "+$850 this month",
                    smooth_line_chart_svg()
                ),
                premium_top_card(
                    "Monthly Savings Rate", 
                    "28%", 
                    "(Goal: 30%)",
                    premium_circular_gauge()
                ),
                premium_top_card(
                    "Investment Portfolio Growth", 
                    "$12,400", 
                    "+$12,400 YTD",
                    smooth_line_chart_svg(fill_gradient=True)
                ),
                columns=rx.breakpoints(initial="1", md="2", xl="3"),
                spacing="6",
                width="100%",
            ),
            
            # Middle Row
            rx.grid(
                # Income Statement Chart
                chart_card(
                    title="Monthly Income Statement Analysis: Spending & Earnings",
                    controls=rx.hstack(
                        rx.select(["2024"], default_value="2024", size="2", variant="soft", radius="medium", color_scheme="gray"),
                        rx.button("Filters", size="2", variant="soft", radius="medium", color_scheme="gray"),
                        spacing="2",
                    ),
                    content=rx.box(
                        premium_area_chart_svg(),
                        width="100%",
                        height="100%", 
                        min_height="350px",
                    ),
                    footer=rx.hstack(
                        rx.hstack(rx.box(width="10px", height="10px", bg="#4B7F64", border_radius="3px"), rx.text("Gross Income", font_size="12px", font_weight="500", color="#4B5563")),
                        rx.hstack(rx.box(width="10px", height="10px", bg="#A5D6BD", border_radius="3px"), rx.text("Total Expenses", font_size="12px", font_weight="500", color="#4B5563")),
                        spacing="4",
                        justify="end",
                        width="100%",
                    ),
                    min_height="360px",
                    chart_height="350px",
                ),
                
                # Treemap
                chart_card(
                    title="Portfolio Allocation Treemap",
                    content=rx.box(
                        premium_treemap_svg(),
                        width="100%",
                        height="100%",
                        min_height="350px",
                    ),
                    min_height="360px",
                    chart_height="350px",
                ),
                
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="2fr 1fr"
                ),
                spacing="6",
                width="100%",
            ),
            
            # Bottom Row
            rx.grid(
                # Heatmap
                chart_card(
                    title="Spending Velocity & Trends Heat Map",
                    content=rx.hstack(
                        rx.vstack(
                            rx.text("Jan", font_size="12px", font_weight="500", color="#6B7280"),
                            rx.text("Feb", font_size="12px", font_weight="500", color="#6B7280"),
                            rx.text("Mar", font_size="12px", font_weight="500", color="#6B7280"),
                            rx.text("Apr", font_size="12px", font_weight="500", color="#6B7280"),
                            spacing="3",
                            padding_top="4px",
                        ),
                        rx.box(
                            premium_heatmap_svg(),
                            width="100%",
                            height="100%",
                            min_height="200px",
                        ),
                        spacing="4",
                        width="100%",
                        height="100%",
                    ),
                    min_height="260px",
                    chart_height="200px",
                ),
                
                # Expenses Summary
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text("Top Expenses & Cash Flow Summary", font_weight="600", font_size="16px", color="#111827"),
                            rx.icon("ellipsis", size=18, color="#9CA3AF", cursor="pointer"),
                            justify="between",
                            width="100%",
                        ),
                        rx.grid(
                            # Left Col
                            rx.vstack(
                                rx.text("Top Expenses by Category (Dec 2024)", font_size="13px", font_weight="600", color="#374151"),
                                rx.vstack(
                                    rx.hstack(
                                        rx.text("Housing", width="90px", font_size="13px", color="#4B5563"),
                                        rx.box(
                                            rx.box(width="70%", height="100%", bg="#4B7F64", border_radius="4px"),
                                            width="100%", height="8px", bg="#F3F4F6", border_radius="4px"
                                        ),
                                        rx.text("$2,500", font_size="13px", font_weight="600", color="#111827", width="60px", text_align="right"),
                                        rx.text("▼ 2.5%", font_size="11px", font_weight="500", color="#EF4444", width="50px", text_align="right"),
                                        width="100%",
                                        align="center",
                                        spacing="3",
                                    ),
                                    rx.hstack(
                                        rx.text("Food & Dining", width="90px", font_size="13px", color="#4B5563"),
                                        rx.box(
                                            rx.box(width="45%", height="100%", bg="#5FAD81", border_radius="4px"),
                                            width="100%", height="8px", bg="#F3F4F6", border_radius="4px"
                                        ),
                                        rx.text("$950", font_size="13px", font_weight="600", color="#111827", width="60px", text_align="right"),
                                        rx.text("▼ 0.9%", font_size="11px", font_weight="500", color="#EF4444", width="50px", text_align="right"),
                                        width="100%",
                                        align="center",
                                        spacing="3",
                                    ),
                                    rx.hstack(
                                        rx.text("Transport", width="90px", font_size="13px", color="#4B5563"),
                                        rx.box(
                                            rx.box(width="25%", height="100%", bg="#88C9A1", border_radius="4px"),
                                            width="100%", height="8px", bg="#F3F4F6", border_radius="4px"
                                        ),
                                        rx.text("$450", font_size="13px", font_weight="600", color="#111827", width="60px", text_align="right"),
                                        rx.text("▼ 1.7%", font_size="11px", font_weight="500", color="#EF4444", width="50px", text_align="right"),
                                        width="100%",
                                        align="center",
                                        spacing="3",
                                    ),
                                    spacing="4",
                                    width="100%",
                                ),
                                width="100%",
                                spacing="4",
                            ),
                            # Right Col
                            rx.vstack(
                                rx.hstack(
                                    rx.text("Monthly Cash Flow", font_size="13px", font_weight="600", color="#374151"),
                                    rx.hstack(rx.icon("bar-chart-3", size=14, color="#9CA3AF"), rx.icon("wallet", size=14, color="#9CA3AF"), spacing="2"),
                                    justify="between",
                                    width="100%",
                                ),
                                rx.vstack(
                                    rx.hstack(
                                        rx.box(rx.icon("arrow-up-right", size=14, color="#059669"), bg="#ECFDF5", padding="4px", border_radius="6px"),
                                        rx.text("Inflow:", font_size="13px", color="#6B7280"),
                                        rx.spacer(),
                                        rx.text("$15,200", font_size="13px", font_weight="600", color="#111827"),
                                        rx.text("(+3.5%)", font_size="11px", font_weight="500", color="#059669"),
                                        width="100%",
                                        align="center",
                                    ),
                                    rx.hstack(
                                        rx.box(rx.icon("arrow-down-right", size=14, color="#DC2626"), bg="#FEF2F2", padding="4px", border_radius="6px"),
                                        rx.text("Outflow:", font_size="13px", color="#6B7280"),
                                        rx.spacer(),
                                        rx.text("$4,200", font_size="13px", font_weight="600", color="#111827"),
                                        rx.text("(+1.2%)", font_size="11px", font_weight="500", color="#DC2626"),
                                        width="100%",
                                        align="center",
                                    ),
                                    rx.divider(border_color="#F3F4F6"),
                                    rx.hstack(
                                        rx.box(rx.icon("trending-up", size=14, color="#059669"), bg="#ECFDF5", padding="4px", border_radius="6px"),
                                        rx.text("Net Flow:", font_size="13px", font_weight="600", color="#374151"),
                                        rx.spacer(),
                                        rx.text("+$11,000", font_size="14px", font_weight="700", color="#059669"),
                                        width="100%",
                                        align="center",
                                    ),
                                    spacing="3",
                                    width="100%",
                                ),
                                width="100%",
                                spacing="4",
                            ),
                            columns=rx.breakpoints(initial="1", md="2"),
                            spacing="6",
                            width="100%",
                        ),
                        spacing="5",
                        width="100%",
                    ),
                    bg="white",
                    padding="24px",
                    border_radius="20px",
                    border="1px solid #F3F4F6",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02), 0 2px 4px -1px rgba(0, 0, 0, 0.02)",
                    height="100%",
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
        background="#F9FAFB", # Clean light grey background
    )
