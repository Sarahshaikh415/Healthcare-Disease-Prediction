import streamlit as st
import pandas as pd
import joblib
import sqlite3
from datetime import datetime
from utils.pdf_generator import generate_pdf

DATABASE = r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\database\healthcare.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def create_prediction_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            patient_name TEXT,

            age INTEGER,

            glucose REAL,

            blood_pressure REAL,

            skin_thickness REAL,

            insulin REAL,

            bmi REAL,

            diabetes_pedigree REAL,

            pregnancies INTEGER,

            prediction TEXT,

            probability REAL,

            created_at TEXT

        )
    """)

    conn.commit()

    conn.close()
    
model = joblib.load(r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\models\final_model.pkl")

scaler = joblib.load(r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\models\scaler.pkl")

def show_prediction():

    st.title("🩺 Disease Prediction")
    st.markdown("---")

    with st.form("prediction_form"):

        patient_name = st.text_input("Patient Name")

        pregnancies = st.number_input(
            "Pregnancies",
            min_value=0,
            max_value=20,
            value=0
        )

        glucose = st.number_input("Glucose", min_value=0.0)

        blood_pressure = st.number_input("Blood Pressure", min_value=0.0)

        skin_thickness = st.number_input("Skin Thickness", min_value=0.0)

        insulin = st.number_input("Insulin", min_value=0.0)

        bmi = st.number_input("BMI", min_value=0.0)

        diabetes_pedigree = st.number_input(
            "Diabetes Pedigree Function",
            min_value=0.0,
            format="%.3f"
        )

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120
        )

        submit = st.form_submit_button("Predict")

    if submit:

        input_data = pd.DataFrame([{
            "Pregnancies": pregnancies,
            "Glucose": glucose,
            "BloodPressure": blood_pressure,
            "SkinThickness": skin_thickness,
            "Insulin": insulin,
            "BMI": bmi,
            "DiabetesPedigreeFunction": diabetes_pedigree,
            "Age": age
        }])

        scaled_data = scaler.transform(input_data)

        prediction = model.predict(scaled_data)[0]

        probability = model.predict_proba(scaled_data)[0][1]

        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("❌ High Risk")
            prediction_text = "High Risk"
        else:
            st.success("✅ Low Risk")
            prediction_text = "Low Risk"

        st.metric(
            "Risk Probability",
            f"{probability*100:.2f}%"
        )

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO predictions(
                patient_name,
                age,
                glucose,
                blood_pressure,
                skin_thickness,
                insulin,
                bmi,
                diabetes_pedigree,
                pregnancies,
                prediction,
                probability,
                created_at
            )
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                patient_name,
                age,
                glucose,
                blood_pressure,
                skin_thickness,
                insulin,
                bmi,
                diabetes_pedigree,
                pregnancies,
                prediction_text,
                float(probability),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
        )

        conn.commit()
        conn.close()

        st.success("✅ Prediction Saved")
        patient = {

        "name":patient_name,

        "age":age,

        "bmi":bmi

        }
        pdf_file = generate_pdf(

        patient,

        prediction_text,

        probability

        )
        with open(

        pdf_file,

        "rb"

        ) as pdf:

            st.download_button(

                label="📄 Download Report",

                data=pdf,

                file_name="Patient_Report.pdf",

                mime="application/pdf"

            )
