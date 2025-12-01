"""Simple heuristics for mapping raw transaction data to categories."""

from __future__ import annotations

from typing import Tuple

# Keywords mapped to a high-level bucket
CATEGORY_KEYWORDS: dict[str, str] = {
    "supermarket": "Needs",
    "grocery": "Needs",
    "groceries": "Needs",
    "market": "Needs",
    "restaurant": "Wants",
    "dining": "Wants",
    "food": "Wants",
    "salary": "Income",
    "payroll": "Income",
    "bonus": "Income",
}

# Explicit merchant name mapping to override keyword defaults
MERCHANT_OVERRIDES: dict[str, str] = {
    "carrefour": "Needs",
    "mcdonald": "Wants",
    "mcdo": "Wants",
}


def _normalize(value: str) -> str:
    """Lowercase helper for comparisons."""

    return value.strip().lower()


def map_category(category: str, merchant: str, amount: float) -> Tuple[str, str]:
    """Map a raw transaction to a normalized bucket and type.

    The heuristic intentionally biases towards expense classifications unless
    a clear income signal is present (e.g., salary/payroll). This keeps
    unrecognized entries from being mis-reported as income.
    """

    normalized_category = _normalize(category)
    normalized_merchant = _normalize(merchant)

    # Merchant overrides take precedence
    if normalized_merchant in MERCHANT_OVERRIDES:
        bucket = MERCHANT_OVERRIDES[normalized_merchant]
    elif normalized_category in CATEGORY_KEYWORDS:
        bucket = CATEGORY_KEYWORDS[normalized_category]
    else:
        # Fall back to discretionary spending
        bucket = "Income" if normalized_category == "income" else "Wants"

    txn_type = "income" if bucket == "Income" else "expense"

    # If the amount is negative but we guessed income, treat as expense
    if amount < 0 and txn_type == "income":
        bucket = "Wants"
        txn_type = "expense"

    return bucket, txn_type
