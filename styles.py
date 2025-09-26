import streamlit as st

PRIMARY_BLUE = "#0A84FF"   # iOS-like blue
NEUTRAL_GREY = "#8E8E93"   # iOS-like grey

def inject_global_styles():
    st.markdown(
        f"""
        <style>
        /* Import Poppins */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');

        html, body, [class*="css"] {{
          font-family: 'Poppins', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen,
                       Ubuntu, Cantarell, 'Helvetica Neue', Arial, 'Apple Color Emoji',
                       'Segoe UI Emoji', 'Segoe UI Symbol', sans-serif !important;
        }}

        /* Centered layout max width */
        .main .block-container {{
          max-width: 860px;
          padding-top: 1.5rem;
          padding-bottom: 4rem;
        }}

        /* Summary banner chips */
        .chip-row {{
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
          margin: 8px 0 16px 0;
        }}
        .chip {{
          display: inline-flex;
          align-items: center;
          padding: 10px 14px;
          border-radius: 999px;
          background: #F2F2F7; /* iOS grey background */
          color: #111;
          font-weight: 500;
          box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }}
        .chip .label {{
          color: {NEUTRAL_GREY};
          margin-right: 8px;
          font-weight: 500;
        }}
        .chip .value {{
          color: #111;
          font-weight: 600;
        }}

        /* Warning badge */
        .warn {{
          background: #FFF4E5;
          color: #7a3d00;
          border: 1px solid #ffd9a8;
        }}

        /* Primary button look (Streamlit buttons inherit this) */
        div.stButton > button:first-child {{
          background: {PRIMARY_BLUE};
          color: white;
          border: none;
          border-radius: 999px;
          padding: 10px 16px;
          font-weight: 600;
          box-shadow: 0 2px 6px rgba(10,132,255,0.25);
        }}
        div.stButton > button:first-child:hover {{
          filter: brightness(1.05);
        }}

        /* Metric-like cards (used for outputs) */
        .metric-card {{
          background: #FFFFFF;
          border-radius: 16px;
          padding: 16px 18px;
          box-shadow: 0 1px 4px rgba(0,0,0,0.06);
          border: 1px solid #eee;
          margin-bottom: 12px;
        }}
        .metric-title {{
          color: {NEUTRAL_GREY};
          font-weight: 500;
          font-size: 0.95rem;
          margin-bottom: 6px;
        }}
        .metric-value {{
          font-size: 1.4rem;
          font-weight: 700;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

def chip(label: str, value: str, warn: bool = False):
    css_class = "chip warn" if warn else "chip"
    st.markdown(
        f"""
        <div class="chip-row">
          <div class="{css_class}">
            <span class="label">{label}</span>
            <span class="value">{value}</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def chip_row(items: list[tuple[str, str]], warning_text: str | None = None):
    chips_html = "".join(
        [f'<div class="chip"><span class="label">{lbl}</span><span class="value">{val}</span></div>'
         for (lbl, val) in items]
    )
    warn_html = f'<div class="chip warn"><span class="value">{warning_text}</span></div>' if warning_text else ""
    st.markdown(
        f"""
        <div class="chip-row">
          {chips_html}
          {warn_html}
        </div>
        """,
        unsafe_allow_html=True
    )