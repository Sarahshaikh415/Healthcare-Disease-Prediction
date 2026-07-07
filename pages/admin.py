import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import (
    get_connection,
    total_users,
    total_predictions,
    high_risk_count,
    low_risk_count,
    get_all_users,
    get_recent_activities,
    search_users,
    update_user,
    delete_user,
    reset_password,
    log_activity
)


def show_admin_dashboard():

    # ---------------------------------------
    # Admin Authentication
    # ---------------------------------------

    if st.session_state.get("role") != "admin":
        st.error("❌ Access Denied")
        st.stop()

    st.title("👨‍💼 Admin Panel")
    st.markdown("---")

    # ---------------------------------------
    # Tabs
    # ---------------------------------------

    dashboard_tab, users_tab, analytics_tab = st.tabs(
        [
            "📊 Dashboard",
            "👥 User Management",
            "📈 Analytics"
        ]
    )

    # ====================================================
    # Dashboard
    # ====================================================

    with dashboard_tab:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "👥 Users",
            total_users()
        )

        col2.metric(
            "📋 Predictions",
            total_predictions()
        )

        col3.metric(
            "🔴 High Risk",
            high_risk_count()
        )

        col4.metric(
            "🟢 Low Risk",
            low_risk_count()
        )

        st.markdown("---")

        st.subheader("📝 Recent Activity")

        activities = get_recent_activities()

        if activities:

            activity_df = pd.DataFrame(activities)

            st.dataframe(
                activity_df,
                use_container_width=True
            )

        else:

            st.info("No activity available.")

    # ====================================================
    # User Management
    # ====================================================

    with users_tab:

        st.subheader("👥 User Management")

        search = st.text_input(
            "Search User"
        )

        if search:

            users = search_users(search)

        else:

            users = get_all_users()

        df = pd.DataFrame(users)

        st.dataframe(
            df,
            use_container_width=True
        )

        st.markdown("---")

        # -----------------------------
        # Update User
        # -----------------------------

        st.subheader("✏ Update User")

        user_id = st.number_input(
            "User ID",
            min_value=1,
            step=1
        )

        full_name = st.text_input(
            "Full Name"
        )

        email = st.text_input(
            "Email"
        )

        role = st.selectbox(
            "Role",
            [
                "user",
                "admin"
            ]
        )

        if st.button("Update User"):

            update_user(
                user_id,
                full_name,
                email,
                role
            )

            log_activity(
                st.session_state.username,
                f"Updated User {user_id}"
            )

            st.success("User Updated Successfully")

            st.rerun()

        st.markdown("---")

        # -----------------------------
        # Reset Password
        # -----------------------------

        st.subheader("🔑 Reset Password")

        reset_user = st.number_input(
            "User ID ",
            min_value=1,
            step=1,
            key="reset_user"
        )

        new_password = st.text_input(
            "New Password",
            type="password"
        )

        if st.button("Reset Password"):

            reset_password(
                reset_user,
                new_password
            )

            log_activity(
                st.session_state.username,
                f"Reset Password of User {reset_user}"
            )

            st.success("Password Reset Successfully")

            st.rerun()

        st.markdown("---")

        # -----------------------------
        # Delete User
        # -----------------------------

        st.subheader("🗑 Delete User")

        delete_id = st.number_input(
            "Delete User ID",
            min_value=1,
            step=1,
            key="delete_user"
        )

        if st.button("Delete User"):

            if delete_id == 1:

                st.error("Default Admin cannot be deleted.")

            else:

                delete_user(delete_id)

                log_activity(
                    st.session_state.username,
                    f"Deleted User {delete_id}"
                )

                st.success("User Deleted")

                st.rerun()

    # ====================================================
    # Analytics
    # ====================================================

    with analytics_tab:

        st.subheader("📈 Prediction Analytics")

        conn = get_connection()

        prediction_df = pd.read_sql_query(
            """
            SELECT prediction,
                   COUNT(*) AS total
            FROM predictions
            GROUP BY prediction
            """,
            conn
        )

        conn.close()

        if prediction_df.empty:

            st.info("No prediction data available.")

        else:

            col1, col2 = st.columns(2)

            with col1:

                fig = px.pie(
                    prediction_df,
                    names="prediction",
                    values="total",
                    hole=0.55,
                    title="Prediction Distribution"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with col2:

                fig = px.bar(
                    prediction_df,
                    x="prediction",
                    y="total",
                    color="prediction",
                    text="total",
                    title="Prediction Count"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )