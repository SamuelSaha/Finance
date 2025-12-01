import reflex as rx
from backend.domain.contracts import TimeRangePreset, ForecastMethod

class UIState(rx.State):
    """
    Global UI State for shared controls (Time Range, Forecast).
    This acts as the 'Context' for the application.
    """
    
    # Global Time Range
    # Default to ALL_TIME or sensible default
    time_range: str = TimeRangePreset.ALL_TIME.value
    
    def set_time_range(self, value: str):
        self.time_range = value

    # Forecast Settings
    show_forecast: bool = True
    forecast_method: str = ForecastMethod.LINEAR.value
    
    def toggle_forecast(self):
        self.show_forecast = not self.show_forecast
        
    def set_forecast_method(self, value: str):
        self.forecast_method = value
