
import streamlit as st

st.set_page_config(
    page_title="CivicLens | Chennai Civic Analytics",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

import ui

ui.apply_styles()

home = st.Page(
    "pages/0_Home_Dashboard.py",
    title="Home Dashboard",
    icon="🏠",
    default=True
)

complaints = st.Page(
    "pages/1_Complaint_Analysis.py",
    title="Complaint Analysis",
    icon="📊"
)

area = st.Page(
    "pages/2_Area_Analysis.py",
    title="Area Analysis",
    icon="📍"
)

trends = st.Page(
    "pages/3_Trends_Insights.py",
    title="Trends & Insights",
    icon="📈"
)

admin = st.Page(
    "pages/4_Admin_Dashboard.py",
    title="Admin Dashboard",
    icon="🔐"
)

navigation = st.navigation(
    [home, complaints, area, trends, admin],
    position="hidden"
)

with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 8px 25px;">
        <div style="
            font-size: 25px;
            font-weight: 800;
            color: #F3EDFF;
        ">
            <span style="color:#A879E8;">◆</span>
            CivicLens
        </div>
        <div style="
            color:#8994AE;
            font-size:11px;
            letter-spacing:1.5px;
            margin-top:5px;
        ">
            URBAN INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<p style="font-size:11px; color:#78849F; '
        'letter-spacing:1.5px; padding-left:10px;">'
        'WORKSPACE</p>',
        unsafe_allow_html=True
    )

    st.page_link(
        home,
        label="Home Dashboard",
        icon="🏠"
    )

    st.page_link(
        complaints,
        label="Complaint Analysis",
        icon="📊"
    )

    st.page_link(
        area,
        label="Area Analysis",
        icon="📍"
    )

    st.page_link(
        trends,
        label="Trends & Insights",
        icon="📈"
    )

    st.markdown("---")

    st.markdown(
        '<p style="font-size:11px; color:#78849F; '
        'letter-spacing:1.5px; padding-left:10px;">'
        'MANAGEMENT</p>',
        unsafe_allow_html=True
    )

    st.page_link(
        admin,
        label="Admin Dashboard",
        icon="🔐"
    )

    st.markdown("""
    <div style="
        position:fixed;
        bottom:20px;
        color:#697590;
        font-size:11px;
        padding-left:10px;
    ">
        CivicLens • Chennai<br>
        Independent Portfolio Project
    </div>
    """, unsafe_allow_html=True)

navigation.run()
