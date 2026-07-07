import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

DATABASE = r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\database\healthcare.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def show_dashboard():

    st.title("🩺 Healthcare Disease Prediction Dashboard")

    st.markdown("---")

    username = st.session_state.get(
        "username",
        "User"
    )

    st.success(
        f"Welcome, {username} 👋"
    )

    today = datetime.now()

    st.write(
        f"📅 {today.strftime('%d %B %Y')}"
    )

    conn = get_connection()

    try:

        df = pd.read_sql_query(
            "SELECT * FROM predictions",
            conn
        )

    except:

        df = pd.DataFrame()

    conn.close()

    total_predictions = len(df)

    if len(df):

        high_risk = len(
            df[df["prediction"] == "High Risk"]
        )

        low_risk = len(
            df[df["prediction"] == "Low Risk"]
        )

    else:

        high_risk = 0
        low_risk = 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📋 Total Predictions",
        total_predictions
    )

    col2.metric(
        "🔴 High Risk",
        high_risk
    )

    col3.metric(
        "🟢 Low Risk",
        low_risk
    )

    col4.metric(
        "🤖 Best Model",
        "XGBoost"
    )
    
    left, right = st.columns(2)
    
    with left:
        
        if not df.empty:

            chart = px.pie(

                df,

                names="prediction",

                hole=0.6,

                title="Risk Distribution"

            )

            st.plotly_chart(
                chart,
                use_container_width=True
            )
    with right:
        
        if not df.empty:

            df["created_at"] = pd.to_datetime(
                df["created_at"]
            )   

            trend = (

                df

                .groupby(

                    df["created_at"].dt.date

                )

                .size()

                .reset_index(name="Predictions")

            )

            fig = px.line(

                trend,

                x="created_at",

                y="Predictions",

                markers=True,

                title="Prediction Trend"

            )

            st.plotly_chart(

                fig,

                use_container_width=True

            )
    left2, right2 = st.columns(2)
    
    with left2:
        fig = px.histogram(

            df,

            x="age",

            nbins=20,

            title="Patient Age Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )
        
    with right2:
        fig = px.histogram(

            df,

            x="bmi",

            nbins=20,

            title="BMI Distribution"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )
    
    st.subheader("📋 Recent Predictions")

    st.dataframe(

        df.tail(10),

        use_container_width=True

    )

    st.subheader("🔴 High Risk Patients")
    
    high_df = df[

        df["prediction"] == "High Risk"

        ]
    st.dataframe(

        high_df,

        use_container_width=True

    )
    
    fig.update_layout(

        template="plotly_white",

        title_x=0.5,

        height=400

    )
        
