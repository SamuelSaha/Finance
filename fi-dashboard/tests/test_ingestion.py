import pytest
from backend.ingestion.category_mapping import map_category

def test_category_mapping():
    # Test basic mapping
    assert map_category("Supermarket", "Carrefour", 50.0) == ("Needs", "expense")
    assert map_category("Restaurant", "McDo", 20.0) == ("Wants", "expense")
    assert map_category("Salary", "Employer", 2000.0) == ("Income", "income")
    
    # Test fallback
    assert map_category("Unknown", "Something", -10.0) == ("Wants", "expense")
    assert map_category("Unknown", "Something", -10.0) == ("Wants", "expense") # Negative amount usually expense
