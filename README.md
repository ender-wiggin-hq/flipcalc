# FlipCalc — List/Sell Planner (MVP)

A single-screen Streamlit app to plan when to list your flipped furniture and what to list/sell it for.

## Features
- Furniture dropdown (Dresser, Nightstand, Couch, Chair, Table, Bed, Other)
- Purchase Date & Target Sell-By Date (calendar pickers)
- Auto List-By Date = Sell-By − 14 days (tooltip shown)
- Linear % increase over purchase price (0–150%, step 5; default 30%)
- Static 15% discount from List → Sell
- Outputs: List-By Date, Days to List/Sell, Target List Price, Target Sell Price, Profit
- iOS-inspired UI: Poppins font, rounded buttons, subtle shadows

## Math
- `Sell Price (raw) = Purchase Price × (1 + % increase)`
- `List Price (raw) = Sell Price / (1 − 0.15)`
- Prices rounded to nearest $5; Profit = (rounded Sell) − Purchase

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

No external integrations. No persistence. MVP for Sprint-1 portfolio.