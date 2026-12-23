
import streamlit as st
import pandas as pd
from datetime import date

import database
import ui


database.create_table()
ui.render_header()

ui.page_intro(
    "CHENNAI CIVIC REPORTS",
    "A clearer view of our city",
    "CivicLens is an independent project that organises "
    "citizen-submitted demo reports about everyday urban issues."
)


# --------------------------------------------------
# COMPLAINT SUBMISSION FORM
# --------------------------------------------------

with st.container(border=True):

    ui.panel_heading(
        "Report an urban issue",
       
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


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

ui.footer()
