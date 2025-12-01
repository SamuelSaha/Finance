# Major UI/UX Improvements

## Summary
Implemented a comprehensive set of UI/UX improvements based on a "top engineer" critique. The focus was on increasing information density, clarifying data contracts, normalizing controls, and improving the overall "premium" feel and usability of the dashboard.

## Changes by Page

### 1. Dashboard (`dashboard_page.py`)
- **Layout & Density**: Increased chart sizes significantly (min-height 350px) to improve readability and data/ink ratio.
- **Top Cards**: Increased the size of mini-charts within top cards.
- **Grid**: Enforced a tighter grid layout.

### 2. Debt & Credit (`debt_page.py`)
- **Terminology**: Renamed "Debt Payoff Projection" to "Liability Amortization Projection" to decouple UI from implementation details.
- **Filters**: Changed generic "1M/1Y/All" filters to domain-specific "1 Year | 5 Years | Full Term".
- **Clarity**: Explicitly labeled "Optimized Path" as "Snowball Method".
- **Table**: Added visual sort affordances (icons) and dynamic color-coding for APR (Green/Orange/Red) to highlight high-interest debt.
- **Credit Score**: Added "FICO Score 8" label and range (300-850) context.

### 3. Cash Flow (`cash_flow_page.py`)
- **Title & Controls**: Renamed main chart to "Cash Flow Analysis & Forecast" to resolve conflict with "Past 6 Months" title vs Forecast toggle. Added labels to controls ("Show Forecast", "Year").
- **Forecast**: Added explicit "Forecast Method: Linear Projection" label to manage user expectations.
- **Sizing**: Increased main chart size to 350px.

### 4. Investments (`investments_page.py`)
- **Title**: Renamed "Portfolio Growth vs Net Deposits" to "Portfolio Performance".
- **Legend**: Added explicit text explaining the stacked area chart (Net Deposits vs Market Gains).
- **Filters**: Clarified "Time Range" label for filters.
- **Sizing**: Increased main chart size to 350px.

## Design Philosophy Applied
- **Information Density**: Charts now occupy 40-60% of card height.
- **Explicit Contracts**: UI now explains *how* things are calculated (e.g., Forecast Method, Snowball Method).
- **System Thinking**: Standardized control layouts and filter labels where possible.
