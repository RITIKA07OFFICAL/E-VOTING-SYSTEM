import streamlit as st
import sqlite3
import joblib
import numpy as np
from face_auth import register_face, verify_face

# Load model
model = joblib.load("fraud_model.pkl")

# DB connection
conn = sqlite3.connect("voting.db", check_same_thread=False)
cursor = conn.cursor()

st.title("🗳️ AI E-Voting System")

menu = ["Register", "Login", "Vote", "Results"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- REGISTER ----------------
if choice == "Register":
    st.subheader("Register User")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Register"):
        success, message = register_face(user)

        if not success:
            st.error(message)
        else:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (user, pwd)
            )
            conn.commit()
            st.success(message)

# ---------------- LOGIN ----------------
elif choice == "Login":
    st.subheader("Login")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (user, pwd))
        data = cursor.fetchone()

        if data:
            if verify_face(user):
                st.session_state.user_id = data[0]
                st.success("Face Verified + Login Success")
            else:
                st.error("Face verification failed!")
        else:
            st.error("Invalid credentials")

# ---------------- VOTE ----------------
elif choice == "Vote":
    if "user_id" not in st.session_state:
        st.warning("Login first!")
    else:
        st.subheader("Vote Now")

        candidate = st.selectbox("Candidate", ["A", "B", "C"])

        if st.button("Submit Vote"):
            user_id = st.session_state.user_id

            cursor.execute("SELECT voted FROM users WHERE user_id=?", (user_id,))
            voted = cursor.fetchone()[0]

            if voted == 1:
                st.error("Already voted!")
            else:
                # ML Features
                device = np.random.randint(1, 50)
                ip = np.random.randint(1, 100)
                time = np.random.randint(0, 24)

                features = np.array([[user_id, device, ip, time]])
                fraud = model.predict(features)[0]

                cursor.execute(
                    "INSERT INTO votes (user_id, candidate, fraud) VALUES (?, ?, ?)",
                    (user_id, candidate, int(fraud))
                )

                cursor.execute("UPDATE users SET voted=1 WHERE user_id=?", (user_id,))
                conn.commit()

                if fraud == 1:
                    st.warning("⚠️ Suspicious vote detected")
                else:
                    st.success("Vote recorded successfully")

# ---------------- RESULTS ----------------
elif choice == "Results":
    st.subheader("Election Results")

    cursor.execute("SELECT candidate, COUNT(*) FROM votes GROUP BY candidate")
    results = cursor.fetchall()

    for r in results:
        st.write(f"Candidate {r[0]}: {r[1]} votes")