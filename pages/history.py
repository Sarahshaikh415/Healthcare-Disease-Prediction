import streamlit as st
import pandas as pd
import sqlite3

DATABASE = r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\database\healthcare.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def load_history():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM predictions ORDER BY id DESC",
        conn
    )

    conn.close()

    return df

def delete_prediction(record_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM predictions WHERE id=?",
        (record_id,)
    )

    conn.commit()

    conn.close()

def show_history():

    st.title("📋 Prediction History")

    st.markdown("---")

    df = load_history()

    if df.empty:

        st.info("No prediction records found.")

        return

    search = st.text_input("Search Patient")

    if search:

        df = df[
            df["patient_name"].str.contains(
                search,
                case=False
            )
        ]

    prediction_filter = st.selectbox(
        "Risk Level",
        [
            "All",
            "High Risk",
            "Low Risk"
        ]
    )

    if prediction_filter != "All":

        df = df[
            df["prediction"] == prediction_filter
        ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        len(df)
    )

    col2.metric(
        "High Risk",
        len(
            df[df["prediction"] == "High Risk"]
        )
    )

    col3.metric(
        "Low Risk",
        len(
            df[df["prediction"] == "Low Risk"]
        )
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download CSV",
        csv,
        "prediction_history.csv",
        "text/csv"
    )

    st.subheader("Delete Record")

    record_id = st.number_input(
        "Record ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_prediction(record_id)

        st.success("Record deleted successfully.")

        st.rerun()
        
