
import streamlit as st
import pandas as pd
import plotly.express as px

import database
import ui


# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------

database.create_table()
ui.render_header()

df = pd.DataFrame(database.get_complaints())

ui.page_intro(
    "CHENNAI CIVIC REPORTS",
    "Complaint Analysis",
    "A closer look at the issues residents have reported."
)


# --------------------------------------------------
# PREPARE DATA
# --------------------------------------------------

if "status" not in df.columns:
    df["status"] = "Pending"

if not df.empty:
    df["status"] = (
        df["status"]
        .fillna("Pending")
        .astype(str)
        .str.strip()
        .str.title()
    )

total_reports = len(df)

areas_count = (
    df["area"].dropna().astype(str).str.strip().replace("", pd.NA).nunique()
    if not df.empty else 0
)

categories_count = (
    df["category"].nunique()
    if not df.empty else 0
)


# --------------------------------------------------
# SUMMARY CARDS
# --------------------------------------------------

st.write("")

m1, m2, m3 = st.columns(3, gap="medium")

with m1:
    ui.metric_card(
        "Total Reports",
        total_reports,
        "Reports submitted to this demo"
    )

with m2:
    ui.metric_card(
        "Areas Mentioned",
        areas_count,
        "Distinct area names"
    )

with m3:
    ui.metric_card(
        "Issue Categories",
        categories_count,
        "Civic issue types"
    )

st.markdown(
    "<hr style='border:0; border-top:1px solid #A99DA3; margin:20px 0 24px 0;'>",
    unsafe_allow_html=True
)

# --------------------------------------------------
# EMPTY STATE
# --------------------------------------------------

if df.empty:

    st.info(
        "No complaints have been submitted yet. "
        "Reports will appear here once they are added."
    )

else:

    # --------------------------------------------------
    # CATEGORY DATA
    # --------------------------------------------------

    category_counts = (
        df["category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Reports")
        .sort_values("Reports", ascending=True)
    )

    purple_colors = [
        "#75415F",
        "#A66A91",
        "#C29BC7",
        "#D9C5E3",
        "#E9DCEB"
    ]

    # --------------------------------------------------
    # CHARTS
    # --------------------------------------------------

    st.write("")

    left_chart, right_chart = st.columns(
        [1.5, 1],
        gap="large"
    )

    # CATEGORY DISTRIBUTION

    with left_chart:

        ui.panel_heading(
            "Category Distribution",
            "Number of reports across civic issue categories."
        )

        bar_fig = px.bar(
            category_counts,
            x="Reports",
            y="Category",
            orientation="h",
            text="Reports"
        )

        bar_fig.update_traces(
            marker_color="#A66A91",
            texttemplate="%{x}",
            textposition="outside",
            textfont=dict(color="#000000", size=12),
            cliponaxis=False,
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Reports: %{x}"
                "<extra></extra>"
            )
        )

        bar_fig.update_layout(
            height=300,
            template="plotly_white",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(
                family="Arial",
                color="#000000",
                size=12
            ),
            margin=dict(l=5, r=30, t=15, b=35),
            xaxis=dict(
                title="Number of Reports",
                showgrid=True,
                gridcolor="#F0EAF0",
                zeroline=False,
                rangemode="tozero"
            ),
            yaxis=dict(
                title=None,
                showgrid=False
            ),
            showlegend=False
        )

        st.plotly_chart(
            bar_fig,
            width="stretch",
            config={"displayModeBar": False}
        )

    # CATEGORY SHARE

    with right_chart:

        ui.panel_heading(
            "Category Share",
            "Percentage of reports by issue type."
        )

        donut_fig = px.pie(
            category_counts,
            names="Category",
            values="Reports",
            hole=0.62
        )

        donut_fig.update_traces(
            marker=dict(
                colors=purple_colors,
                line=dict(
                    color="#FFFCF7",
                    width=3
                )
            ),
            textinfo="percent",
            textposition="inside",
            insidetextfont=dict(
                color="#FFFFFF",
                size=11
            ),
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Reports: %{value}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        donut_fig.update_layout(
            height=300,
            template="plotly_white",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(
                family="Arial",
                color="#000000",
                size=11
            ),
            margin=dict(l=5, r=5, t=10, b=45),
            legend=dict(
                orientation="h",
                yanchor="top",
                y=-0.08,
                xanchor="center",
                x=0.5,
                font=dict(
                    color="#000000",
                    size=10
                ),
                title_text=""
            )
        )

        st.plotly_chart(
            donut_fig,
            width="stretch",
            config={"displayModeBar": False}
        )

    # --------------------------------------------------
    # TABLES
    # --------------------------------------------------

    st.write("")

    left_table, right_table = st.columns(
        [1.5, 1],
        gap="large"
    )

    # COMPLAINT TABLE

    with left_table:

        ui.panel_heading(
            "Complaint Records",
            "Submitted reports arranged by complaint ID."
        )

        complaint_table = df[
            [
                "id",
                "category",
                "area",
                "date_reported",
                "status"
            ]
        ].copy()

        complaint_table = complaint_table.sort_values(
            by="id",
            ascending=True
        )

        complaint_table.columns = [
            "ID",
            "Category",
            "Area",
            "Date Reported",
            "Status"
        ]

        st.dataframe(
            complaint_table,
            width="stretch",
            height=280,
            hide_index=True,
            column_config={
                "ID": st.column_config.NumberColumn(
                    "ID",
                    format="%d"
                )
            }
        )

    # STATUS SUMMARY

    with right_table:

        ui.panel_heading(
            "Report Status",
            "Current progress of submitted complaints."
        )

        status_names = [
            "Pending",
            "In Progress",
            "Resolved"
        ]

        status_counts = [
            int((df["status"] == status).sum())
            for status in status_names
        ]

        status_percentages = [
            round((count / total_reports) * 100, 1)
            for count in status_counts
        ]

        status_summary = pd.DataFrame({
            "Status": status_names,
            "Reports": status_counts,
            "Share": [
                f"{percentage:.1f}%"
                for percentage in status_percentages
            ]
        })

        st.dataframe(
            status_summary,
            width="stretch",
            height=165,
            hide_index=True
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

ui.footer()
