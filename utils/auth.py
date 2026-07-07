import hashlib
import streamlit as st

from utils.database import get_connection


# -----------------------------
# Password Hashing
# -----------------------------
def hash_password(password: str) -> str:
    """
    Convert a plain-text password into a SHA-256 hash.
    """
    return hashlib.sha256(password.encode()).hexdigest()


# -----------------------------
# Register User
# -----------------------------
def register_user(
    username,
    password,
    full_name="",
    email="",
    role="user"
):
    """
    Register a new user.
    """

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users
            (
                username,
                password,
                full_name,
                email,
                role
            )

            VALUES (?, ?, ?, ?, ?)
            """,
            (
                username,
                hash_password(password),
                full_name,
                email,
                role
            )
        )

        conn.commit()

        return True

    except Exception as e:

        print(e)

        return False

    finally:

        conn.close()


# -----------------------------
# Login
# -----------------------------
def login(username, password):
    """
    Authenticate a user.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *

        FROM users

        WHERE username=?
        AND password=?
        """,
        (
            username,
            hash_password(password)
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user


# -----------------------------
# Logout
# -----------------------------
def logout():

    st.session_state.logged_in = False

    st.session_state.pop("username", None)

    st.session_state.pop("role", None)


# -----------------------------
# Change Password
# -----------------------------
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


# -----------------------------
# Check Username Exists
# -----------------------------
def user_exists(username):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id

        FROM users

        WHERE username=?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    return user is not None