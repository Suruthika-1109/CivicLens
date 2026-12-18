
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
# CHECK DATA
# --------------------------------------------------

if df.empty:

    st.info(
        "No complaints have been submitted yet. "
        "Reports will appear here once they are added."
    )

else:

    # Standardise status values
    if "status" not in df.columns:
        df["status"] = "Pending"

    df["status"] = (
        df["status"]
        .fillna("Pending")
        .astype(str)
        .str.strip()
        .str.title()
    )

    total_reports = len(df)

    # --------------------------------------------------
    # CATEGORY DATA
    # --------------------------------------------------

    category_counts = (
        df["category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Reports")
    )

    category_counts = category_counts.sort_values(
        "Reports",
        ascending=True
    )

    # --------------------------------------------------
    # TOP ROW - TWO CHARTS
    # --------------------------------------------------

    left_chart, right_chart = st.columns(
        [1.8, 1],
        gap="medium"
    )

    # CATEGORY DISTRIBUTION BAR CHART

    with left_chart:

        with st.container(border=True):

            ui.panel_heading(
                "Category Distribution",
                "Reports received across civic issue categories."
            )

            bar_fig = px.bar(
                category_counts,
                x="Reports",
                y="Category",
                orientation="h",
                text="Reports"
            )

            bar_fig.update_traces(
                marker=dict(
                    color="#A66A91",
                    line=dict(
                        color="#75415F",
                        width=0.5
                    )
                ),
                texttemplate="%{x}",
                textposition="outside",
                textfont=dict(
                    color="#000000",
                    size=12
                ),
                cliponaxis=False,
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Reports: %{x}"
                    "<extra></extra>"
                )
            )

            bar_fig.update_layout(
                height=285,
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(
                    family="Arial",
                    color="#000000",
                    size=12
                ),
                margin=dict(
                    l=5,
                    r=35,
                    t=10,
                    b=40
                ),
                xaxis=dict(
                    title=dict(
                        text="Number of Reports",
                        font=dict(
                            color="#000000",
                            size=12
                        )
                    ),
                    tickfont=dict(
                        color="#000000",
                        size=11
                    ),
                    showgrid=True,
                    gridcolor="#EDE5EA",
                    zeroline=False,
                    rangemode="tozero"
                ),
                yaxis=dict(
                    title=None,
                    tickfont=dict(
                        color="#000000",
                        size=11
                    ),
                    showgrid=False
                ),
                showlegend=False
            )

            st.plotly_chart(
                bar_fig,
                width="stretch",
                config={"staticPlot": True}
            )

    # CATEGORY SHARE DONUT CHART

    with right_chart:

        with st.container(border=True):

            ui.panel_heading(
                "Category Share",
                "Share of total reports."
            )

            purple_colors = [
                "#75415F",
                "#A66A91",
                "#C29BC7",
                "#D9C5E3",
                "#E9DCEB"
            ]

            donut_fig = px.pie(
                category_counts,
                names="Category",
                values="Reports",
                hole=0.58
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
                height=265,
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(
                    family="Arial",
                    color="#000000",
                    size=11
                ),
                margin=dict(
                    l=5,
                    r=5,
                    t=5,
                    b=35
                ),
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
                config={"staticPlot": True}
            )

    # --------------------------------------------------
    # BOTTOM ROW - COMPLAINTS AND STATUS TABLES
    # --------------------------------------------------

    st.write("")

    left_table, right_table = st.columns(
        [1.8, 1],
        gap="medium"
    )

    # COMPLAINT DETAILS TABLE

    with left_table:

        with st.container(border=True):

            ui.panel_heading(
                "Recent Complaints",
                "Submitted reports, arranged by complaint ID."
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
                height=260,
                hide_index=True,
                column_config={
                    "ID": st.column_config.NumberColumn(
                        "ID",
                        format="%d"
                    ),
                    "Category": st.column_config.TextColumn(
                        "Category"
                    ),
                    "Area": st.column_config.TextColumn(
                        "Area"
                    ),
                    "Date Reported": st.column_config.TextColumn(
                        "Date Reported"
                    ),
                    "Status": st.column_config.TextColumn(
                        "Status"
                    )
                }
            )

    # REPORT STATUS SUMMARY TABLE

    with right_table:

        with st.container(border=True):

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
                "Share": status_percentages
            })

            styled_status = (
                status_summary.style
                .format({
                    "Reports": "{:d}",
                    "Share": "{:.1f}%"
                })
                .map(
                    lambda value:
                    "background-color: #F1E7EF; "
                    "color: #493044; "
                    "border-color: #DED0DC;"
                )
            )

            # Compact status table
            st.dataframe(
                styled_status,
                width="stretch",
                height=155,
                hide_index=True
            )

            st.markdown(
                f"""
                <div style="
                    padding-top: 5px;
                    margin-top: 0;
                    color: #000000;
                    font-size: 14px;
                    font-weight: 700;
                ">
                    Total complaints: {total_reports}
                </div>
                """,
                unsafe_allow_html=True
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

ui.footer()
