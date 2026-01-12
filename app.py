import streamlit as st
import random
import pandas as pd
import uuid
import sqlite3
from datetime import datetime

# App Title
st.title("❤️ Love Calculator ❤️")

# User Inputs
name1 = st.text_input("Enter Your Name")
name2 = st.text_input("Enter Your Partner's Name")

# Create unique ID for each browser session
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())


# Create database table (runs once)
@st.cache_resource
def init_db():
    conn = sqlite3.connect('love_data.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS users 
                    (session_id TEXT, name1 TEXT, name2 TEXT, 
                     love_score INTEGER, time TEXT)''')
    conn.commit()
    conn.close()


init_db()


# Save user data to database
def save_data(data):
    conn = sqlite3.connect('love_data.db')
    df = pd.DataFrame([data])
    df.to_sql('users', conn, if_exists='append', index=False)
    conn.close()


# Calculate Love Button
if st.button("💕 Calculate Love"):
    if name1 and name2:
        love_score = random.randint(50, 100)
        st.success(f"💖 Your Love Score: **{love_score}%**")

        # Save to database
        user_data = {
            "session_id": st.session_state.session_id,
            "name1": name1,
            "name2": name2,
            "love_score": love_score,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        save_data(user_data)
        st.balloons()  # 🎈 Celebration!
    else:
        st.error("⚠️ Please enter both names!")

# Separator
st.markdown("---")

# Admin Panel
st.subheader("🔐 Admin Panel")
admin_pass = st.text_input("Enter Password", type="password")

if admin_pass == "admin123":
    # Show ALL user data
    conn = sqlite3.connect('love_data.db')
    df = pd.read_sql('SELECT * FROM users ORDER BY time DESC', conn)
    conn.close()

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Users", len(df))
        st.metric("Highest Score", df['love_score'].max() if len(df) > 0 else 0)
    with col2:
        st.metric("Average Score", round(df['love_score'].mean(), 1) if len(df) > 0 else 0)

    st.dataframe(df, use_container_width=True)
else:
    st.warning("❌ Wrong password!")
