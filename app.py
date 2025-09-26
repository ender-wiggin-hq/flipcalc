from __future__ import annotations
import streamlit as st
from datetime import date
from dateutil.relativedelta import relativedelta

from calc import (
    DISCOUNT_DEFAULT, LIST_LEAD_DAYS,
    compute_prices, compute_list_by, days_until, format_date_long
)
from styles import inject_global_styles, chip_row

FURNITURE_OPTIONS = ["Dresser", "Nightstand", "Couch", "Chair", "Table", "Bed", "Other"]
PCT_OPTIONS = list(range(0, 151, 5))  # 0..150 by 5
DEFAULT_PCT = 30

def fmt_money(n: int | float) -> str:
    return f"${n:,.0f}"

def main():
    st.set_page_config(page_title="FlipCalc — List/Sell Planner", layout="centered")
    inject_global_styles()

    st.title("FlipCalc - Furniture Flip Calculator")

    # --- Inputs / Outputs layout
    col_left, col_right = st.columns([1, 1], gap="large")

    # Left column — Inputs
    with col_left:
        item = st.selectbox("Furniture Type", FURNITURE_OPTIONS, index=0)

        # Dates
        today = date.today()
        default_purchase = today
        default_sell_by = today + relativedelta(days=30)

        purchase_date = st.date_input("Purchase Date", value=default_purchase)
        sell_by = st.date_input("Target Sell-By Date", value=default_sell_by)

        # Validate date order
        if sell_by < purchase_date:
            st.error("Sell-By date must be on or after Purchase date.")
            st.stop()

        # Money + % increase
        purchase_price = st.number_input("Purchase Price ($)", min_value=0, step=1, value=0)
        pct_idx = PCT_OPTIONS.index(DEFAULT_PCT) if DEFAULT_PCT in PCT_OPTIONS else 0
        percent_increase = st.selectbox("% Increase (linear)", options=PCT_OPTIONS, index=pct_idx,
                                        help="Increase over purchase price; rounded to nearest $5 for outputs.")

    # Derived dates
    list_by = compute_list_by(sell_by, LIST_LEAD_DAYS)
    days_to_list = days_until(list_by, today=today)
    days_to_sell = days_until(sell_by, today=today)

    # Pricing calcs (uses static 15% discount)
    prices = compute_prices(float(purchase_price), int(percent_increase), discount=DISCOUNT_DEFAULT)
    sell_price = prices["sell_price"]
    list_price = prices["list_price"]
    profit = prices["profit"]

    # Summary banner (top)
    banner_items = [
        ("List by", format_date_long(list_by)),
        ("List", fmt_money(list_price)),
        ("Target sell", fmt_money(sell_price)),
        ("Profit", fmt_money(profit)),
    ]
    warn_text = "Heads up: Your list-by date has already passed." if days_to_list < 0 else None
    chip_row(banner_items, warning_text=warn_text)

    # Right column — Outputs
    with col_right:
        st.subheader("📅 List-By Date")
        st.write(format_date_long(list_by))
        st.caption("ℹ️ We recommend listing 14 days before your sell-by date.")

        st.subheader("⏰ Days until List-By")
        list_label = f"{abs(days_to_list)} days" if days_to_list >= 0 else f"Overdue by {abs(days_to_list)} days"
        st.write(list_label)

        st.subheader("📆 Days until Sell-By")
        sell_label = f"{abs(days_to_sell)} days" if days_to_sell >= 0 else f"Past by {abs(days_to_sell)} days"
        st.write(sell_label)

        st.subheader("💰 Target List Price")
        st.write(fmt_money(list_price))

        st.subheader("🎯 Target Sell Price")
        st.write(fmt_money(sell_price))

        st.subheader("📈 Profit")
        st.write(fmt_money(profit))

    # Footer / notes
    st.caption("Discount from list→sell is fixed at 15% in this MVP. Prices are rounded to the nearest $5.")

if __name__ == "__main__":
    main()