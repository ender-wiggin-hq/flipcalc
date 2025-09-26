from __future__ import annotations
from datetime import date, timedelta

DISCOUNT_DEFAULT = 0.15  # 15% static discount from list -> sell
LIST_LEAD_DAYS = 14      # list 14 days before sell-by

def round_to_nearest_5(x: float) -> int:
    """Round to the nearest $5 increment."""
    return int(round(x / 5.0)) * 5

def format_date_long(d: date) -> str:
    """
    Format like 'September 25, 2025' in a cross-platform way.
    Avoids %-d / %#d differences by inserting the day manually.
    """
    return d.strftime(f"%B {d.day}, %Y")

def compute_prices(purchase_price: float, percent_increase: int, discount: float = DISCOUNT_DEFAULT) -> dict:
    """
    Linear % increase (not CAGR). Discount applies from List -> Sell.
    Rounds List and Sell prices to nearest $5, and uses rounded Sell for Profit.
    Returns dict with sell_price, list_price, profit (all ints).
    """
    if purchase_price < 0:
        raise ValueError("Purchase price must be ≥ 0.")
    if percent_increase < 0 or percent_increase > 150:
        raise ValueError("Percent increase must be in [0, 150].")
    if not (0 <= discount < 1):
        raise ValueError("Discount must be in [0, 1).")

    inc = percent_increase / 100.0
    sp_raw = purchase_price * (1.0 + inc)
    lp_raw = sp_raw / (1.0 - discount)

    sell_price = round_to_nearest_5(sp_raw)
    list_price = round_to_nearest_5(lp_raw)
    profit = int(round(sell_price - purchase_price))

    return {
        "sell_price": sell_price,
        "list_price": list_price,
        "profit": profit
    }

def compute_list_by(sell_by: date, lead_days: int = LIST_LEAD_DAYS) -> date:
    """Return the date that is lead_days before sell_by."""
    return sell_by - timedelta(days=lead_days)

def days_until(target: date, today: date | None = None) -> int:
    """Days from today until target (negative if in the past)."""
    today = today or date.today()
    return (target - today).days