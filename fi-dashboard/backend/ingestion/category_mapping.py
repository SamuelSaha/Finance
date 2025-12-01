from typing import Tuple

def map_category(raw_category: str, description: str, amount: float) -> Tuple[str, str]:
    """
    Maps raw category/description to (category_group, category_type).
    
    Groups: Needs, Wants, Growth, Tax, Fee, Transfer
    Types: income, expense, investment, tax, fee, transfer
    """
    raw = raw_category.lower() if raw_category else ""
    desc = description.lower()
    
    # Basic logic - expand this with more rules or a config file later
    if "salary" in raw or "salaire" in raw:
        return "Income", "income"
    
    if "dividend" in raw or "dividende" in raw:
        return "Growth", "income" # Passive income
        
    if "groceries" in raw or "alimentation" in raw or "supermarket" in raw:
        return "Needs", "expense"
        
    if "restaurant" in raw or "bar" in raw:
        return "Wants", "expense"
        
    if "subscription" in raw or "abonnement" in raw:
        return "Wants", "expense" # Could be Needs depending on what it is
        
    if "tax" in raw or "impot" in raw:
        return "Tax", "tax"
        
    if "fee" in raw or "frais" in raw:
        return "Fee", "fee"
        
    if "transfer" in raw or "virement" in raw:
        return "Transfer", "transfer"
        
    # Default fallback: unknown categories are treated as discretionary expenses
    return ("Wants", "expense") # Assume unclassified spending is discretionary
