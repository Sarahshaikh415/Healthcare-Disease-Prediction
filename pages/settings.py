import streamlit as st
import sqlite3
import hashlib

DATABASE = r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\database\healthcare.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def change_password(username, new_password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET password=?
        WHERE username=?
        """,
        (
            hash_password(new_password),
            username
        )
    )

    conn.commit()
    conn.close()

def clear_prediction_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM predictions"
    )

    conn.commit()
    conn.close()

def reset_database():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DROP TABLE IF EXISTS predictions"
    )

    conn.commit()
    conn.close()

def show_settings():

    st.title("⚙ Settings")

    st.markdown("---")

    username = st.session_state.get(
        "username",
        "Unknown"
    )

    st.subheader("User Profile")

    st.write(
        f"Username : {username}"
    )

    st.subheader("Change Password")

    new_password = st.text_input(
        "New Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Update Password"):

        if new_password != confirm_password:

            st.error("Passwords do not match.")

        elif len(new_password) < 6:

            st.error(
                "Password must contain at least 6 characters."
            )

        else:

            change_password(
                username,
                new_password
            )

            st.success(
                "Password updated successfully."
            )

    st.subheader("Prediction History")

    if st.button("Clear Prediction History"):

        clear_prediction_history()

        st.success("Prediction history cleared.")

    st.subheader("Danger Zone")

    if st.button("Reset Database"):

        reset_database()

        st.success("Database reset successfully.")

    st.subheader("Application Information")

    st.info(
        """
Healthcare Disease Prediction System

Version : 1.0

Models:
• Logistic Regression
• Random Forest
• XGBoost

Built with:
• Python
• Streamlit
• SQLite
• Scikit-Learn
"""
    )
    
