import streamlit as st

# ==========================
# Database
# ==========================
from utils.database import (
    create_tables,
    create_prediction_table,
    create_activity_logs_table,
    log_activity
)

# ==========================
# Authentication
# ==========================
from utils.auth import (
    login,
    logout,
    register_user
)

# ==========================
# Helpers
# ==========================
from utils.helpers import load_css

# ==========================
# Pages
# ==========================
from pages.dashboard import show_dashboard
from pages.prediction import show_prediction
from pages.history import show_history
from pages.settings import show_settings
from pages.admin import show_admin_dashboard
from pages.chatbot import show_chatbot

# ==========================
# App Configuration
# ==========================
st.set_page_config(
    page_title="Healthcare Disease Prediction",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================
# Load CSS
# ==========================
load_css()

# ==========================
# Create Database Tables
# ==========================
create_tables()
create_prediction_table()
create_activity_logs_table()

# ==========================
# Create Default Admin
# ==========================
register_user(
    username="admin",
    password="admin123",
    full_name="Administrator",
    email="admin@example.com",
    role="admin"
)

# ==========================
# Session State
# ==========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "role" not in st.session_state:
    st.session_state.role = ""

# =====================================================
# LOGIN PAGE
# =====================================================
if not st.session_state.logged_in:

    st.markdown(
        """
# 🩺 Healthcare Disease Prediction System

### AI Powered Diabetes Prediction
"""
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login", use_container_width=True):

        user = login(username, password)

        if user:

            st.session_state.logged_in = True
            st.session_state.username = user["username"]
            st.session_state.role = user["role"]

            log_activity(
                user["username"],
                "Logged In"
            )

            st.success("Login Successful")

            st.rerun()

        else:

            st.error("Invalid Username or Password")

# =====================================================
# MAIN APPLICATION
# =====================================================
else:

    with st.sidebar:

        st.title("🩺 Navigation")

        st.write(f"👤 **{st.session_state.username}**")
        st.write(f"🔑 **Role:** {st.session_state.role}")

        st.divider()

        # -----------------------
        # Admin Navigation
        # -----------------------
        if st.session_state.role == "admin":

            page = st.radio(
                "Go To",
                [
                    "Dashboard",
                    "Prediction",
                    "History",
                    "AI Assistant",
                    "Admin Panel",
                    "Settings"
                ]
            )

        # -----------------------
        # User Navigation
        # -----------------------
        else:

            page = st.radio(
                "Go To",
                [
                    "Dashboard",
                    "Prediction",
                    "History",
                    "AI Assistant",
                    "Settings"
                ]
            )

        st.divider()

        if st.button("Logout", use_container_width=True):

            log_activity(
                st.session_state.username,
                "Logged Out"
            )

            logout()

            st.rerun()

    # =====================================================
    # PAGE ROUTING
    # =====================================================

    if page == "Dashboard":

        show_dashboard()

    elif page == "Prediction":

        show_prediction()

    elif page == "History":

        show_history()

    elif page == "AI Assistant":

    
        show_chatbot()

    elif page == "Admin Panel":

        show_admin_dashboard()

    elif page == "Settings":

        show_settings()