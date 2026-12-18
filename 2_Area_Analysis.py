
import streamlit as st
import pandas as pd
import plotly.express as px

import database
import ui


database.create_table()
ui.render_header()

df = pd.DataFrame(database.get_complaints())

ui.page_intro(
    "WHERE REPORTS COME FROM",
    "Area Analysis",
    "Explore how reports are distributed across the areas entered by residents."
)


if df.empty:

    st.info("No reports are available for area analysis yet.")

else:

    df["area"] = (
        df["area"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    area_counts = (
        df.groupby("area")
        .size()
        .reset_index(name="Reports")
        .sort_values("Reports", ascending=False)
    )

    total_reports = len(df)
    total_areas = df["area"].nunique()
    average_reports = round(total_reports / total_areas, 1)

    highest_area = area_counts.iloc[0]["area"]
    highest_count = int(area_counts.iloc[0]["Reports"])

    # --------------------------------------------------
    # METRICS
    # --------------------------------------------------

    m1, m2, m3 = st.columns(3)

    with m1:
        ui.metric_card(
            "Total Reports",
            total_reports,
            "All submitted reports"
        )

    with m2:
        ui.metric_card(
            "Areas Covered",
            total_areas,
            "Distinct entered area names"
        )

    with m3:
        ui.metric_card(
            "Highest Reporting Area",
            highest_area,
            f"{highest_count} reports"
        )

    # --------------------------------------------------
    # CHARTS
    # --------------------------------------------------

    st.divider()

    left, right = st.columns([1.5, 1], gap="medium")

    # --------------------------------------------------
    # REPORTS BY AREA - BAR CHART
    # --------------------------------------------------

    with left:

        with st.container(border=True):

            ui.panel_heading(
                "Reports by Area",
                "Areas with the highest number of reports."
            )

            bar_data = area_counts.head(10).sort_values(
                "Reports",
                ascending=True
            )

            fig = px.bar(
                bar_data,
                x="Reports",
                y="area",
                orientation="h",
                text="Reports"
            )

            fig.update_traces(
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

            fig.update_layout(
                height=340,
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
                    b=45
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
                fig,
                width="stretch",
                config={"staticPlot": True}
            )

    # --------------------------------------------------
    # AREA SHARE - DONUT CHART
    # --------------------------------------------------

    with right:

        with st.container(border=True):

            ui.panel_heading(
                "Area Share",
                "Share of reports among the leading areas."
            )

            pie_data = area_counts.head(6).copy()

            if len(area_counts) > 6:
                other_count = int(
                    area_counts.iloc[6:]["Reports"].sum()
                )

                pie_data = pd.concat([
                    pie_data,
                    pd.DataFrame({
                        "area": ["Other areas"],
                        "Reports": [other_count]
                    })
                ], ignore_index=True)

            fig = px.pie(
                pie_data,
                names="area",
                values="Reports",
                hole=0.56,
                color_discrete_sequence=ui.CHART_COLORS
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent",
                insidetextfont=dict(
                    color="#FFFFFF",
                    size=11
                ),
                marker=dict(
                    line=dict(
                        color="#FFFCF7",
                        width=3
                    )
                ),
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Reports: %{value}<br>"
                    "Share: %{percent}"
                    "<extra></extra>"
                )
            )

            fig.update_layout(
                height=300,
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
                    b=45
                ),
                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.10,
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
                fig,
                width="stretch",
                config={"staticPlot": True}
            )

    # --------------------------------------------------
    # AREA SUMMARY
    # --------------------------------------------------

    st.divider()

    with st.container(border=True):

        ui.panel_heading(
            "Area Summary",
            "Report totals and percentage share by area."
        )

        area_table = area_counts.copy()

        area_table["Share"] = (
            area_table["Reports"] / total_reports * 100
        ).round(1)

        area_table.columns = [
            "Area",
            "Number of Reports",
            "Share (%)"
        ]

        st.dataframe(
            area_table,
            width="stretch",
            height=min(350, 42 + len(area_table) * 35),
            hide_index=True
        )

    st.caption(
        "Area names are based on the text entered in demo reports. "
        "Different spellings may appear separately unless normalised "
        "by the database."
    )


ui.footer()
