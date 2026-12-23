
import streamlit as st
import pandas as pd

import database
import ui


# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------

database.create_table()
ui.render_header()

# Password eye icon visibility and panel styling
st.markdown(
    """
    <style>
    button[data-testid="stInputPasswordToggle"] {
        color: #FFFFFF !important;
        background: transparent !important;
        border: none !important;
        opacity: 1 !important;
        visibility: visible !important;
        display: flex !important;
    }

    button[data-testid="stInputPasswordToggle"] svg {
        color: #FFFFFF !important;
        stroke: #FFFFFF !important;
        fill: none !important;
        opacity: 1 !important;
        visibility: visible !important;
        display: block !important;
        width: 20px !important;
        height: 20px !important;
    }

    button[data-testid="stInputPasswordToggle"]:hover {
        background: rgba(255, 255, 255, 0.12) !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

ui.page_intro(
    "REPORT MANAGEMENT",
    "Admin Dashboard",
    "Review submitted demo reports and manage their status."
)


# --------------------------------------------------
# ADMIN LOGIN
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

        username = st.text_input(
            "Username",
            key="admin_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="admin_password"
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

    top_left, top_right = st.columns([5, 1])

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
        # 1. REPORT REVIEW
        # --------------------------------------------------

        st.subheader("Report Review")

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

        if hasattr(ui, "metric_separator"):
            ui.metric_separator()

        # --------------------------------------------------
        # 2. ALL COMPLAINTS
        # --------------------------------------------------

        with st.container(border=True):

            ui.panel_heading(
                "All Complaints."
            )

            all_sorted = df.sort_values(
                by="id",
                ascending=True
            )

            display_df = all_sorted[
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
                    45 + len(display_df) * 35
                ),
                hide_index=True
            )

        # --------------------------------------------------
        # 3. UPDATE COMPLAINT
        # --------------------------------------------------

        with st.container(border=True):

            ui.panel_heading(
                "Update Complaint."
            )

            # AREA SELECTION

            area_options = ["All Areas"] + sorted(
                df["area"].dropna().astype(str).unique().tolist()
            )

            selected_area = st.selectbox(
                "Select Area",
                area_options,
                key="admin_update_area"
            )

            area_df = df.copy()

            if selected_area != "All Areas":

                area_df = area_df[
                    area_df["area"].astype(str) == selected_area
                ]

            # COMPLAINT ID SELECTION

            if area_df.empty:

                st.info(
                    "No complaints available in this area."
                )

            else:

                complaint_ids = (
                    area_df["id"]
                    .astype(int)
                    .sort_values(ascending=True)
                    .tolist()
                )

                selected_id = st.selectbox(
                    "Select Complaint ID",
                    complaint_ids,
                    key=f"admin_update_id_{selected_area}"
                )

                selected_complaint = area_df[
                    area_df["id"] == selected_id
                ].iloc[0]

                # SELECTED COMPLAINT DETAILS

                st.markdown("**Selected Complaint Details**")

                detail1, detail2 = st.columns(2)

                with detail1:

                    st.write(
                        f"**Complaint ID:**  \n"
                        f"{selected_complaint['id']}"
                    )

                    st.write(
                        f"**Category:**  \n"
                        f"{selected_complaint['category']}"
                    )

                    st.write(
                        f"**Area:**  \n"
                        f"{selected_complaint['area']}"
                    )

                with detail2:

                    st.write(
                        f"**Date Reported:**  \n"
                        f"{selected_complaint['date_reported']}"
                    )

                    st.write(
                        f"**Current Status:**  \n"
                        f"{selected_complaint['status']}"
                    )

                st.divider()

                # CHANGE COMPLAINT STATUS

                st.markdown("**Change Complaint Status**")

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
                    "Choose New Status",
                    allowed_statuses,
                    index=status_index,
                    key=f"new_status_{selected_id}"
                )

                if st.button(
                    "Save Status",
                    width="stretch",
                    type="primary"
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
