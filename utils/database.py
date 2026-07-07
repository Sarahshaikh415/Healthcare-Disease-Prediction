import sqlite3
from datetime import datetime
import hashlib
DATABASE = r"C:\Users\WIN10\OneDrive\Desktop\sarah\Data Science course\Projects\Healthcare Disease Prediction System\database\healthcare.db"


# ==========================================================
# Database Connection
# ==========================================================

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ==========================================================
# Create Users Table
# ==========================================================

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL,

        full_name TEXT,

        email TEXT UNIQUE,

        role TEXT NOT NULL DEFAULT 'user',

        created_at TEXT DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


# ==========================================================
# Create Prediction Table
# ==========================================================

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

        created_at TEXT DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


# ==========================================================
# Create Activity Log Table
# ==========================================================

def create_activity_logs_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activity_logs(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT NOT NULL,

        activity TEXT NOT NULL,

        created_at TEXT DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


# ==========================================================
# Activity Logger
# ==========================================================

def log_activity(username, activity):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO activity_logs(
            username,
            activity
        )
        VALUES (?,?)
        """,
        (
            username,
            activity
        )
    )

    conn.commit()
    conn.close()


# ==========================================================
# Users
# ==========================================================

def get_all_users():

    conn = get_connection()

    users = conn.execute(
        """
        SELECT *
        FROM users
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return users


def get_user(user_id):

    conn = get_connection()

    user = conn.execute(
        """
        SELECT *
        FROM users
        WHERE id=?
        """,
        (user_id,)
    ).fetchone()

    conn.close()

    return user


def delete_user(user_id):

    conn = get_connection()

    conn.execute(
        """
        DELETE FROM users
        WHERE id=?
        """,
        (user_id,)
    )

    conn.commit()
    conn.close()


def update_role(user_id, role):

    conn = get_connection()

    conn.execute(
        """
        UPDATE users
        SET role=?
        WHERE id=?
        """,
        (
            role,
            user_id
        )
    )

    conn.commit()
    conn.close()


# ==========================================================
# Predictions
# ==========================================================

def get_all_predictions():

    conn = get_connection()

    predictions = conn.execute(
        """
        SELECT *
        FROM predictions
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return predictions


def delete_prediction(prediction_id):

    conn = get_connection()

    conn.execute(
        """
        DELETE FROM predictions
        WHERE id=?
        """,
        (prediction_id,)
    )

    conn.commit()
    conn.close()


# ==========================================================
# Dashboard Statistics
# ==========================================================

def total_users():

    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    conn.close()

    return total


def total_predictions():

    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM predictions"
    ).fetchone()[0]

    conn.close()

    return total


def high_risk_count():

    conn = get_connection()

    total = conn.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE prediction='High Risk'
        """
    ).fetchone()[0]

    conn.close()

    return total


def low_risk_count():

    conn = get_connection()

    total = conn.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE prediction='Low Risk'
        """
    ).fetchone()[0]

    conn.close()

    return total


# ==========================================================
# Activity Logs
# ==========================================================

def get_recent_activities(limit=20):

    conn = get_connection()

    logs = conn.execute(
        """
        SELECT *
        FROM activity_logs
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    conn.close()

    return logs


# ==========================================================
# Database Maintenance
# ==========================================================

def clear_predictions():

    conn = get_connection()

    conn.execute(
        "DELETE FROM predictions"
    )

    conn.commit()
    conn.close()


def reset_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS activity_logs")
    cursor.execute("DROP TABLE IF EXISTS predictions")
    cursor.execute("DROP TABLE IF EXISTS users")

    conn.commit()
    conn.close()

    create_tables()
    create_prediction_table()
    create_activity_logs_table()
    
def search_users(keyword):

    conn = get_connection()

    users = conn.execute(
        """
        SELECT *

        FROM users

        WHERE username LIKE ?
        OR full_name LIKE ?
        OR email LIKE ?

        ORDER BY id DESC
        """,
        (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        )
    ).fetchall()

    conn.close()

    return users

def update_user(
    user_id,
    full_name,
    email,
    role
):

    conn = get_connection()

    conn.execute(
        """
        UPDATE users

        SET

        full_name=?,

        email=?,

        role=?

        WHERE id=?
        """,
        (
            full_name,
            email,
            role,
            user_id
        )
    )

    conn.commit()

    conn.close()
    
def reset_password(
    user_id,
    new_password
):

    password = hashlib.sha256(
        new_password.encode()
    ).hexdigest()

    conn = get_connection()

    conn.execute(
        """
        UPDATE users

        SET password=?

        WHERE id=?
        """,
        (
            password,
            user_id
        )
    )

    conn.commit()

    conn.close()
    
