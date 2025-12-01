# Dashboard Chart Sizing Fixes

## Summary
Fixed sizing and aspect ratio issues for charts in the Dashboard page. Specifically, the smooth line chart and circular gauge were updated to use `preserveAspectRatio="xMidYMid meet"` to prevent distortion and ensure they fit correctly within their containers.

## Changes Made

### 1. Dashboard Page (`dashboard_page.py`)
- **Smooth Line Chart**: Changed `preserveAspectRatio` from `none` to `xMidYMid meet`. This prevents the chart from being stretched disproportionately.
- **Circular Gauge**: Changed fixed `width="100"` `height="100"` to `width="100%"` `height="100%"` and added `preserveAspectRatio="xMidYMid meet"`. This ensures the gauge scales correctly within its responsive container.

## Impact
- ✅ **Dashboard**: Top cards charts (Net Worth, Savings Rate, Portfolio Growth) are now rightfully sized and not distorted.

## Files Modified
- `app/ui/pages/dashboard_page.py`
