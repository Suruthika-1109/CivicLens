
import streamlit as st
import pandas as pd
import plotly.express as px

import database
import ui


database.create_table()
ui.render_header()

df = pd.DataFrame(database.get_complaints())

ui.page_intro(
    "HOW REPORTING CHANGES",
    "Trends & Insights",
    "Follow the number of reports submitted over time."
)


if df.empty:

    st.info("Monthly trends will appear after reports are submitted.")

else:

    df["date_reported"] = pd.to_datetime(
        df["date_reported"],
        errors="coerce"
    )

    df = df.dropna(subset=["date_reported"])

    if df.empty:

        st.info("There are no valid report dates to analyse.")

    else:

        df["Month"] = (
            df["date_reported"]
            .dt.to_period("M")
            .dt.to_timestamp()
        )

        monthly = (
            df.groupby("Month")
            .size()
            .reset_index(name="Reports")
            .sort_values("Month")
        )

        monthly["Month Label"] = (
            monthly["Month"].dt.strftime("%b %Y")
        )

        total_reports = len(df)
        months_recorded = len(monthly)
        monthly_average = round(
            total_reports / months_recorded, 1
        )

        peak_row = monthly.loc[
            monthly["Reports"].idxmax()
        ]

        peak_month = peak_row["Month"].strftime("%B %Y")
        peak_count = int(peak_row["Reports"])

        # --------------------------------------------------
        # METRICS
        # --------------------------------------------------

        m1, m2, m3 = st.columns(3)

        with m1:
            ui.metric_card(
                "Total Reports",
                total_reports,
                "Reports with valid dates"
            )

        with m2:
            ui.metric_card(
                "Months Recorded",
                months_recorded,
                "Months with reports"
            )

        with m3:
            ui.metric_card(
                "Monthly Average",
                monthly_average,
                "Reports per recorded month"
            )

        # --------------------------------------------------
        # PEAK MONTH
        # --------------------------------------------------

        with st.container(border=True):

            st.markdown("### Peak Reporting Month")


            peak_col1, peak_col2 = st.columns(2)

            with peak_col1:
                st.markdown(
                    f"""
                    <div style="
                        color: #000000;
                        font-size: 28px;
                        font-weight: 900;
                        padding: 8px 0;
                    ">
                        {peak_month}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with peak_col2:
                st.markdown(
                    f"""
                    <div style="
                        color: #000000;
                        font-size: 28px;
                        font-weight: 900;
                        padding: 8px 0;
                    ">
                        {peak_count} reports
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        # --------------------------------------------------
        # MONTHLY CHARTS
        # --------------------------------------------------

        st.divider()

        left, right = st.columns(2, gap="medium")

        with left:

            with st.container(border=True):

                ui.panel_heading(
                    "Monthly Reporting Trend",
                    "How report volume changes over time."
                )

                line_fig = px.line(
                    monthly,
                    x="Month Label",
                    y="Reports",
                    markers=True
                )

                line_fig.update_traces(
                    line=dict(
                        color="#75415F",
                        width=3
                    ),
                    marker=dict(
                        color="#A66A91",
                        size=8
                    )
                )

                line_fig.update_layout(
                    height=310,
                    template="plotly_white",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#493A46", size=10),
                    margin=dict(l=10, r=10, t=10, b=55),
                    xaxis_title=None,
                    yaxis_title="Reports",
                    showlegend=False
                )

                st.plotly_chart(
                    line_fig,
                    width="stretch",
                    config={"staticPlot": True}
                )

        with right:

            with st.container(border=True):

                ui.panel_heading(
                    "Monthly Report Comparison",
                    "Compare report totals across recorded months."
                )

                bar_fig = px.bar(
                    monthly,
                    x="Month Label",
                    y="Reports"
                )

                bar_fig.update_traces(
                    marker_color="#A66A91",
                    text="Reports",
                    textposition="outside",
                    cliponaxis=False
                )

                bar_fig.update_layout(
                    height=310,
                    template="plotly_white",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#493A46", size=10),
                    margin=dict(l=10, r=10, t=15, b=55),
                    xaxis_title=None,
                    yaxis_title="Reports",
                    showlegend=False
                )

                st.plotly_chart(
                    bar_fig,
                    width="stretch",
                    config={"staticPlot": True}
                )

        # --------------------------------------------------
        # MONTHLY SUMMARY
        # --------------------------------------------------

        st.divider()

        with st.container(border=True):

            ui.panel_heading(
                "Monthly Summary",
                "Total reports recorded in each month."
            )

            monthly_table = monthly[
                ["Month Label", "Reports"]
            ].copy()

            monthly_table.columns = [
                "Month",
                "Number of Reports"
            ]

            st.dataframe(
                monthly_table,
                width="stretch",
                height=min(300, 42 + len(monthly_table) * 35),
                hide_index=True
            )

        if months_recorded == 1:
            st.caption(
                "More months of reports are needed for meaningful "
                "month-to-month comparisons."
            )


ui.footer()
