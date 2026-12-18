
import streamlit as st
import pandas as pd
from datetime import date

import database
import ui


database.create_table()
ui.render_header()

df = pd.DataFrame(database.get_complaints())

ui.page_intro(
    "CHENNAI CIVIC REPORTS",
    "A clearer view of our city",
    "CivicLens is an independent project that organises "
    "citizen-submitted demo reports about everyday urban issues."
)


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

total_reports = len(df)

if not df.empty and "area" in df.columns:
    total_areas = df["area"].nunique()
else:
    total_areas = 0

if not df.empty and "category" in df.columns:
    total_categories = df["category"].nunique()
else:
    total_categories = 0

st.subheader("At a glance")

m1, m2, m3 = st.columns(3)

with m1:
    ui.metric_card(
        "Total Reports",
        total_reports,
        "Reports submitted to this demo"
    )

with m2:
    ui.metric_card(
        "Areas Mentioned",
        total_areas,
        "Distinct area names"
    )

with m3:
    ui.metric_card(
        "Issue Categories",
        total_categories,
        "Civic issue types"
    )


# --------------------------------------------------
# MAIN CONTENT
# --------------------------------------------------

st.divider()

form_col, info_col = st.columns([1.35, 1], gap="large")

with form_col:

    with st.container(border=True):

        ui.panel_heading(
            "Report an urban issue",
            "Add a demo report using the form below."
        )

        with st.form("complaint_form", clear_on_submit=True):

            category = st.selectbox(
                "Issue category",
                [
                    "Garbage Collection",
                    "Road Damage",
                    "Water Supply",
                    "Streetlights",
                    "Drainage"
                ]
            )

            area = st.text_input(
                "Area or neighbourhood",
                placeholder="Example: Anna Nagar"
            )

            description = st.text_area(
                "Describe the issue",
                placeholder="Briefly explain the issue...",
                height=105
            )

            report_date = st.date_input(
                "Date reported",
                value=date.today(),
                max_value=date.today()
            )

            submitted = st.form_submit_button(
                "Submit Complaint",
                width="stretch"
            )

            if submitted:

                if not area.strip():
                    st.error("Please enter an area or neighbourhood.")

                elif not description.strip():
                    st.error("Please describe the issue.")

                else:
                    database.add_complaint(
                        category,
                        area.strip(),
                        description.strip(),
                        report_date.strftime("%Y-%m-%d")
                    )

                    st.success(
                        "Your complaint has been submitted successfully!"
                    )

                    st.rerun()


with info_col:

    with st.container(border=True):

        ui.panel_heading(
            "About CivicLens",
            "Why this project exists."
        )

        st.write(
            "CivicLens is a student-built urban problem "
            "intelligence platform focused on Chennai."
        )

        st.write(
            "It brings demo reports together so users can "
            "explore issue categories, reporting areas and trends."
        )

        st.write(
            "The project is not connected to Chennai Corporation. "
            "Reports are stored in the project's own database."
        )

    with st.container(border=True):

        ui.panel_heading(
            "How it works"
        )

        st.markdown(
            """
            **01 — Submit**

            Enter an issue category, area and description.

            **02 — Organise**

            The report is stored in the CivicLens database.

            **03 — Explore**

            View category, area and monthly summaries.

            **04 — Manage**

            Use the demo admin page to update report statuses.
            """
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

ui.footer()
