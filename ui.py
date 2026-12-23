
import streamlit as st

# =========================================================
# CIVICLENS COLOUR PALETTE
# =========================================================

BG = "#F4F0E8"
CARD = "#FFFCF7"
PLUM = "#321B35"
VIOLET = "#7868A6"
INDIGO = "#655486"
LAVENDER = "#A99BC9"

TEXT = "#000000"
MUTED = "#000000"
BORDER = "#A99DA3"

CHART_COLORS = [
    "#75415F",
    "#956184",
    "#A98AB1",
    "#C2A8CE",
    "#D9C5E3"
]


# =========================================================
# GLOBAL STYLES
# =========================================================

def apply_styles():

    st.markdown("""
    <style>

    /* MAIN BACKGROUND */

    .stApp,
    [data-testid="stMain"] {
        background-color: #F4F0E8 !important;
    }

    [data-testid="stMain"] .block-container {
        max-width: 1500px;
        padding: 1.25rem 1.7rem 1.5rem;
    }

    /* HIDE DEFAULT HORIZONTAL DIVIDERS */

    hr {
        display: none !important;
        border: none !important;
        height: 0 !important;
    }

    /* MAIN PAGE TEXT */

    [data-testid="stMain"] p,
    [data-testid="stMain"] span,
    [data-testid="stMain"] label,
    [data-testid="stMain"] li,
    [data-testid="stMain"] small,
    [data-testid="stMain"] strong,
    [data-testid="stMain"] em,
    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] h4,
    [data-testid="stMain"] h5,
    [data-testid="stMain"] h6 {
        color: #000000 !important;
    }

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3 {
        font-weight: 650 !important;
    }

    /* METRICS */

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] * {
        color: #000000 !important;
        font-size: 17px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: #000000 !important;
        font-size: 38px !important;
        font-weight: 750 !important;
        line-height: 1.2 !important;
    }

    [data-testid="stMetricDelta"],
    [data-testid="stMetricDelta"] * {
        color: #000000 !important;
        font-size: 14px !important;
        font-weight: 500 !important;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background-color: #321B35 !important;
        border-right: 1px solid #57435A !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* CARDS */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFCF7 !important;
        border: 1px solid #B9AEB3 !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 8px rgba(48,31,43,0.045);
    }

    [data-testid="stVerticalBlockBorderWrapper"] p,
    [data-testid="stVerticalBlockBorderWrapper"] span,
    [data-testid="stVerticalBlockBorderWrapper"] label,
    [data-testid="stVerticalBlockBorderWrapper"] h1,
    [data-testid="stVerticalBlockBorderWrapper"] h2,
    [data-testid="stVerticalBlockBorderWrapper"] h3 {
        color: #000000 !important;
    }

    /* BUTTONS */

    .stButton > button,
    .stFormSubmitButton > button {
        background-color: #7868A6 !important;
        color: #FFFFFF !important;
        border: 1px solid #655486 !important;
        border-radius: 8px !important;
        font-size: 15px !important;
        font-weight: 600 !important;
        min-height: 39px;
    }

    .stButton > button *,
    .stFormSubmitButton > button * {
        color: #FFFFFF !important;
    }

    /* NORMAL INPUTS */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background-color: #FFFCF7 !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-size: 15px !important;
        font-weight: 500 !important;
        border: 1px solid #A99DA3 !important;
        border-radius: 8px !important;
    }

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #000000 !important;
        opacity: 0.7 !important;
    }

    /* DATE REPORTED */

    [data-testid="stDateInput"] {
        width: 100% !important;
    }

    [data-testid="stDateInput"] [data-baseweb="input"],
    [data-testid="stDateInput"] [data-baseweb="base-input"] {
        background-color: #321B35 !important;
        border: 2px solid #7868A6 !important;
        border-radius: 10px !important;
        min-height: 46px !important;
        box-shadow: none !important;
    }

    [data-testid="stDateInput"] input,
    [data-testid="stDateInput"] input[type="text"],
    [data-testid="stDateInput"] input[readonly],
    [data-testid="stDateInput"] input[aria-invalid] {
        background-color: #321B35 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-family: Arial, sans-serif !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        opacity: 1 !important;
        visibility: visible !important;
        caret-color: #FFFFFF !important;
    }

    [data-testid="stDateInput"] [data-baseweb="input"] *,
    [data-testid="stDateInput"] [data-baseweb="base-input"] *,
    [data-testid="stDateInput"] div,
    [data-testid="stDateInput"] span {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    [data-testid="stDateInput"] button {
        background-color: transparent !important;
        color: #FFFFFF !important;
        border: none !important;
    }

    [data-testid="stDateInput"] button svg {
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
        stroke: #FFFFFF !important;
    }

    [data-testid="stDateInput"] [data-baseweb="input"]:focus-within,
    [data-testid="stDateInput"] [data-baseweb="base-input"]:focus-within {
        border: 2px solid #A99BC9 !important;
        box-shadow: 0 0 0 2px rgba(120,104,166,0.18) !important;
    }

    /* CALENDAR POPUP */

    [data-baseweb="calendar"] {
        background: #FFFCF7 !important;
        color: #000000 !important;
    }

    [data-baseweb="calendar"] * {
        color: #000000 !important;
    }

    [data-baseweb="calendar"] button {
        background: #FFFCF7 !important;
        color: #000000 !important;
    }

    [data-baseweb="calendar"] button:hover {
        background: #E9DFED !important;
    }

    [data-baseweb="calendar"] [aria-selected="true"] {
        background: #7868A6 !important;
        color: #FFFFFF !important;
    }

    [data-baseweb="popover"] {
        background: #FFFCF7 !important;
        border: 1px solid #A99DA3 !important;
    }

    /* SELECT BOXES */

    [data-baseweb="select"] {
        background-color: #FFFCF7 !important;
    }

    [data-baseweb="select"] * {
        color: #000000 !important;
        font-weight: 500 !important;
    }

    [role="listbox"] {
        background-color: #FFFCF7 !important;
    }

    [role="option"] {
        color: #000000 !important;
    }

    /* TABLES */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background-color: #FFFCF7 !important;
        color: #000000 !important;
        border: 1px solid #B9AEB3 !important;
        border-radius: 9px !important;
    }

    /* DATAFRAME TOOLBAR */

    [data-testid="stElementToolbar"] {
        opacity: 1 !important;
        visibility: visible !important;
        display: flex !important;
        transform: none !important;
        pointer-events: auto !important;
    }

    [data-testid="stElementToolbar"] button,
    [data-testid="stElementToolbar"] [role="button"] {
        background-color: #FFFFFF !important;
        color: #321B35 !important;
        opacity: 1 !important;
        visibility: visible !important;
        border: 1px solid #B9AEB3 !important;
        border-radius: 6px !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.12) !important;
    }

    [data-testid="stElementToolbar"] button svg,
    [data-testid="stElementToolbar"] [role="button"] svg {
        color: #321B35 !important;
        fill: #321B35 !important;
        stroke: #321B35 !important;
        opacity: 1 !important;
        visibility: visible !important;
    }

    [data-testid="stElementToolbar"] button:hover,
    [data-testid="stElementToolbar"] [role="button"]:hover {
        background-color: #F1E7EF !important;
    }

    /* CHARTS */

    [data-testid="stPlotlyChart"] {
        background-color: #FFFCF7 !important;
        border: 1px solid #B9AEB3 !important;
        border-radius: 11px !important;
        padding: 3px;
    }

    [data-testid="stPlotlyChart"] svg text {
        fill: #000000 !important;
    }

    /* ALERTS */

    [data-testid="stAlert"] * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* PROGRESS BAR */

    .stProgress > div > div > div {
        background-color: #7868A6 !important;
    }

    /* TOP HEADER */

    header[data-testid="stHeader"] {
        background-color: transparent !important;
    }

    /* DATE TEXT OVERRIDE */

    [data-testid="stDateInput"] input,
    [data-testid="stDateInput"] input[type="text"],
    [data-testid="stDateInput"] input[readonly],
    [data-testid="stDateInput"] [data-baseweb="input"] input,
    [data-testid="stDateInput"] [data-baseweb="base-input"] input {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
        font-weight: 600 !important;
    }

    /* MOBILE RESPONSIVE STYLES */

    @media screen and (max-width: 768px) {

        [data-testid="stMain"] .block-container {
            padding: 1rem 0.8rem 1.2rem !important;
        }

        [data-testid="stMetricValue"],
        [data-testid="stMetricValue"] * {
            font-size: 29px !important;
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricLabel"] * {
            font-size: 14px !important;
        }

        [data-testid="stPlotlyChart"] {
            width: 100% !important;
            max-width: 100% !important;
        }

        .stButton > button,
        .stFormSubmitButton > button {
            width: 100%;
            min-height: 44px;
        }
    }

    </style>
    """, unsafe_allow_html=True)


# =========================================================
# PAGE HEADER
# =========================================================

def render_header():

    with st.container():

        left, right = st.columns([2, 1])

        with left:
            st.markdown("### ✦ CivicLens")

        with right:
            st.caption("CHENNAI  |  URBAN INTELLIGENCE")


# =========================================================
# PAGE INTRODUCTION
# =========================================================

def page_intro(eyebrow, title, subtitle):

    st.caption(eyebrow.upper())
    st.title(title)
    st.write(subtitle)


# =========================================================
# METRIC CARD
# =========================================================

def metric_card(label, value, accent="Overview"):

    with st.container(border=True):

        st.markdown(
            f"""
            <div style="
                color:#000000;
                font-size:17px;
                font-weight:600;
                letter-spacing:0.4px;
                margin-bottom:10px;
            ">
                {label.upper()}
            </div>

            <div style="
                color:#000000;
                font-size:42px;
                font-weight:750;
                line-height:1.2;
                margin-bottom:8px;
            ">
                {value}
            </div>

            <div style="
                color:#000000;
                font-size:14px;
                font-weight:500;
            ">
                {accent}
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# METRIC SEPARATOR
# Call this immediately after the metric cards.
# =========================================================

def metric_separator():

    st.markdown(
        """
        <div style="
            width:100%;
            height:1px;
            background-color:#A99DA3;
            margin:22px 0 24px 0;
        "></div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# PANEL HEADING
# =========================================================

def panel_heading(title, subtitle=""):

    st.subheader(title)

    if subtitle:
        st.caption(subtitle)


# =========================================================
# INSIGHT CARD
# =========================================================

def insight_card(label, value, note=""):

    with st.container(border=True):

        st.markdown(
            f"""
            <div style="
                color:#000000;
                font-size:16px;
                font-weight:600;
            ">
                {label}
            </div>

            <div style="
                color:#000000;
                font-size:27px;
                font-weight:750;
            ">
                {value}
            </div>

            <div style="
                color:#000000;
                font-size:14px;
                font-weight:500;
            ">
                {note}
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# FOOTER
# =========================================================

def footer(text=""):

    st.caption(
        text if text else
        "CivicLens  ·  Chennai Urban Problem Intelligence"
    )
