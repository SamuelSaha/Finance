# Layout Fixes for Investments, Debt, and Planning Sections

## Summary
Fixed layout, responsiveness, and design issues in the Investments, Debt & Credit, and Planning pages. The issues included distorted graphs, overflowing content, and lack of horizontal scrolling for tables on smaller screens.

## Changes Made

### 1. Investments Page (`investments_page.py`)
- **Chart Containers**: Added `min_height`, `max_height`, `overflow="hidden"`, and flex centering to `main_portfolio_chart_svg` and `investment_treemap_svg` containers to prevent layout breaking and ensure proper centering.
- **Table Responsiveness**: Wrapped the "Top Holdings" table in a scrollable container with `overflow_x="auto"`.
- **Table Columns**: Added `min_width="700px"` to the table header and rows to ensure columns don't collapse on smaller screens.

### 2. Debt & Credit Page (`debt_page.py`)
- **Chart Containers**: Added responsive constraints (`min_height`, `max_height`, `overflow="hidden"`) to `burndown_chart_svg` and `credit_score_gauge_svg` containers.
- **Table Responsiveness**: Wrapped the "Active Liabilities" table in a scrollable container with `overflow_x="auto"`.
- **Table Columns**: Added `min_width="700px"` to the table header and rows.

### 3. Planning Page (`planning_page.py`)
- **Progress Bar**: Replaced the SVG-based `glowing_progress_bar` with a pure Reflex/CSS implementation using `rx.box`. This fixes the distortion of text and rounded corners when the bar is stretched.
- **Card Sizing**: Changed fixed `height` to `min_height` and `height="auto"` for `planning_summary_card` and `goal_card` to allow content to expand without overflowing.

## Technical Details

### Progress Bar Fix
**Before (SVG):**
```python
<svg ... preserveAspectRatio="none"> ... <text>...</text> </svg>
```
*Issue*: Text and corners were distorted when stretched.

**After (CSS):**
```python
rx.box(
    rx.box(width=f"{percentage}%", ...),
    width="100%", ...
)
```
*Result*: Perfectly responsive bar with no distortion.

### Table Fix
**Before:**
```python
rx.grid(...) # Header
rx.grid(...) # Row
```
*Issue*: Grid collapsed on mobile.

**After:**
```python
rx.box(
    rx.vstack(
        rx.grid(..., min_width="700px"),
        ...
    ),
    overflow_x="auto"
)
```
*Result*: Horizontal scrolling on mobile.

## Impact
- ✅ **Investments**: Charts are centered and constrained; tables are readable on all devices.
- ✅ **Debt**: Burndown chart and gauge are responsive; liabilities table is scrollable.
- ✅ **Planning**: Progress bars look premium and consistent; cards expand to fit content.

## Files Modified
- `app/ui/pages/investments_page.py`
- `app/ui/pages/debt_page.py`
- `app/ui/pages/planning_page.py`
