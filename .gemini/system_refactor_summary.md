# System-Level Refactoring & Contracts

## Summary
Implemented system-level improvements to address the "top engineer" critique regarding data contracts, layout consistency, and state management.

## Key Changes

### 1. Domain Contracts (`backend/domain/contracts.py`)
- **Enums**: Defined `TimeRange`, `DebtStrategy`, `ForecastMethod`, `CreditScoreModel`, `LiabilityType`.
- **Schemas**: Defined Pydantic models for `Liability`, `CreditScore`, `CashFlowSeries`, `PortfolioSeries`.
- **Impact**: Establishes a single source of truth for domain concepts, preventing frontend/backend divergence.

### 2. Standardized UI Components (`app/ui/ui_components.py`)
- **StandardCard**: A new component that enforces a consistent layout (Title, Controls, Content, Footer). This replaces ad-hoc `rx.box` containers.
- **TimeRangePicker**: A reusable component for time selection, ensuring consistent UI across all cards.

### 3. Page Refactoring
- **Debt Page (`debt_page.py`)**: Updated to use `StandardCard` and `TimeRangePicker`. `burndown_chart_svg` now accepts a `DebtStrategy` enum.
- **Cash Flow Page (`cash_flow_page.py`)**: Updated to use `StandardCard` and `TimeRangePicker`. `main_forecast_chart_svg` now accepts a `ForecastMethod` enum.
- **Investments Page (`investments_page.py`)**: Updated to use `StandardCard` and `TimeRangePicker`. `main_portfolio_chart_svg` now accepts a `TimeRange` enum.

## Benefits
- **Consistency**: All cards now look and behave the same.
- **Type Safety**: Using Enums for strategies and methods reduces "magic string" errors.
- **Maintainability**: Centralized components make future updates (e.g., changing card shadow) trivial.
