
import streamlit as st
import pandas as pd

import database
import ui


database.create_table()
ui.render_header()

ui.page_intro(
    "REPORT MANAGEMENT",
    "Admin Dashboard",
    "Review submitted demo reports and manage their status."
)


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

ADMIN_USERNAME = st.secrets["ADMIN_USERNAME"]
ADMIN_PASSWORD = st.secrets["ADMIN_PASSWORD"]

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False


if not st.session_state.admin_logged_in:

    with st.container(border=True):

        ui.panel_heading(
            "Admin Login",
            "Sign in to manage CivicLens demo reports."
        )

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login", width="stretch"):

            if (
                username == ADMIN_USERNAME
                and password == ADMIN_PASSWORD
            ):
                st.session_state.admin_logged_in = True
                st.rerun()

            else:
                st.error("Invalid username or password.")

    ui.footer()

else:

    # --------------------------------------------------
    # LOGOUT
    # --------------------------------------------------

    top_left, top_right = st.columns([4, 1])

    with top_right:
        if st.button("Logout", width="stretch"):
            st.session_state.admin_logged_in = False
            st.rerun()

    # --------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------

    df = pd.DataFrame(database.get_complaints())

    if df.empty:

        st.info("No complaints have been submitted yet.")

    else:

        if "status" not in df.columns:
            df["status"] = "Pending"

        df["status"] = (
            df["status"]
            .fillna("Pending")
            .astype(str)
            .str.strip()
            .str.title()
        )

        # --------------------------------------------------
        # METRICS
        # --------------------------------------------------

        total_count = len(df)

        pending_count = int(
            (df["status"] == "Pending").sum()
        )

        progress_count = int(
            (df["status"] == "In Progress").sum()
        )

        resolved_count = int(
            (df["status"] == "Resolved").sum()
        )

        st.subheader("Report Overview")

        m1, m2, m3, m4 = st.columns(4)

        with m1:
            ui.metric_card(
                "Total Reports",
                total_count,
                "All submitted reports"
            )

        with m2:
            ui.metric_card(
                "Pending",
                pending_count,
                "Awaiting action"
            )

        with m3:
            ui.metric_card(
                "In Progress",
                progress_count,
                "Being handled"
            )

        with m4:
            ui.metric_card(
                "Resolved",
                resolved_count,
                "Marked resolved"
            )

        # --------------------------------------------------
        # SEARCH AND FILTERS
        # --------------------------------------------------

        st.divider()

        with st.container(border=True):

            ui.panel_heading(
                "Find a Complaint",
                "Search by area or description and narrow down the records."
            )

            search_text = st.text_input(
                "Search complaints",
                placeholder="Enter an area or keyword..."
            )

            f1, f2 = st.columns(2)

            with f1:
                category_options = (
                    ["All Categories"]
                    + sorted(
                        df["category"].dropna().unique().tolist()
                    )
                )

                selected_category = st.selectbox(
                    "Category",
                    category_options
                )

            with f2:
                selected_status = st.selectbox(
                    "Status",
                    [
                        "All Statuses",
                        "Pending",
                        "In Progress",
                        "Resolved"
                    ]
                )

        # --------------------------------------------------
        # APPLY FILTERS
        # --------------------------------------------------

        filtered_df = df.copy()

        if search_text.strip():

            mask = (
                filtered_df["area"]
                .astype(str)
                .str.contains(
                    search_text,
                    case=False,
                    na=False
                )
                |
                filtered_df["description"]
                .astype(str)
                .str.contains(
                    search_text,
                    case=False,
                    na=False
                )
            )

            filtered_df = filtered_df[mask]

        if selected_category != "All Categories":

            filtered_df = filtered_df[
                filtered_df["category"] == selected_category
            ]

        if selected_status != "All Statuses":

            filtered_df = filtered_df[
                filtered_df["status"] == selected_status
            ]

        # --------------------------------------------------
        # COMPLAINT TABLE
        # --------------------------------------------------

        st.divider()

        with st.container(border=True):

            ui.panel_heading(
                "All Complaints",
                "Records displayed in ascending complaint ID order."
            )

            if filtered_df.empty:

                st.info("No complaints match the selected filters.")

            else:

                filtered_df = filtered_df.sort_values(
                    by="id",
                    ascending=True
                )

                display_df = filtered_df[
                    [
                        "id",
                        "category",
                        "area",
                        "date_reported",
                        "status"
                    ]
                ].copy()

                display_df.columns = [
                    "Complaint ID",
                    "Category",
                    "Area",
                    "Date Reported",
                    "Status"
                ]

                st.dataframe(
                    display_df,
                    width="stretch",
                    height=min(
                        420,
                        42 + len(display_df) * 35
                    ),
                    hide_index=True
                )

        # --------------------------------------------------
        # UPDATE STATUS
        # --------------------------------------------------

        st.divider()

        with st.container(border=True):

            ui.panel_heading(
                "Update Complaint Status",
                "Choose a complaint and update its current status."
            )

            if not filtered_df.empty:

                complaint_ids = (
                    filtered_df["id"]
                    .astype(int)
                    .sort_values(ascending=True)
                    .tolist()
                )

                selected_id = st.selectbox(
                    "Select Complaint ID",
                    complaint_ids
                )

                selected_complaint = filtered_df[
                    filtered_df["id"] == selected_id
                ].iloc[0]

                d1, d2 = st.columns(2)

                with d1:
                    st.write(
                        f"**Category:** {selected_complaint['category']}"
                    )
                    st.write(
                        f"**Area:** {selected_complaint['area']}"
                    )

                with d2:
                    st.write(
                        f"**Date:** {selected_complaint['date_reported']}"
                    )
                    st.write(
                        f"**Current status:** {selected_complaint['status']}"
                    )

                allowed_statuses = [
                    "Pending",
                    "In Progress",
                    "Resolved"
                ]

                current_status = selected_complaint["status"]

                status_index = (
                    allowed_statuses.index(current_status)
                    if current_status in allowed_statuses
                    else 0
                )

                new_status = st.selectbox(
                    "New status",
                    allowed_statuses,
                    index=status_index
                )

                if st.button(
                    "Save Status",
                    width="stretch"
                ):

                    if new_status == current_status:

                        st.info(
                            "The complaint already has this status."
                        )

                    else:

                        database.update_complaint_status(
                            int(selected_id),
                            new_status
                        )

                        st.success(
                            "Complaint status updated successfully."
                        )

                        st.rerun()

    ui.footer()
