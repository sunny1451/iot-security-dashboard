import streamlit as st
from pymongo import MongoClient
import pandas as pd

st.set_page_config(page_title="IoT Security Monitor", layout="wide")

# ----------------------------
# DATABASE CONNECTION
# ----------------------------

client = MongoClient("mongodb://localhost:27017/")
db = client["iot_security"]

users_collection = db["users"]
alerts_collection = db["alerts"]

# ----------------------------
# SESSION STATE
# ----------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ----------------------------
# REGISTRATION FUNCTION
# ----------------------------

def register_user(name, email, password):

    existing = users_collection.find_one({"email": email})

    if existing:
        st.error("User already exists")
    else:
        users_collection.insert_one({
            "name": name,
            "email": email,
            "password": password
        })

        st.success("Registration successful! Please login.")

# ----------------------------
# LOGIN FUNCTION
# ----------------------------

def login_user(email, password):

    user = users_collection.find_one({
        "email": email,
        "password": password
    })

    if user:
        st.session_state.logged_in = True
        st.session_state.user = user["name"]
    else:
        st.error("Invalid login credentials")

# ----------------------------
# AUTHENTICATION PAGE
# ----------------------------

if not st.session_state.logged_in:

    st.title("IoT Security Monitoring System")

    menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

    if menu == "Register":

        st.subheader("User Registration")

        name = st.text_input("Name")
        email = st.text_input("Gmail")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            register_user(name, email, password)

    elif menu == "Login":

        st.subheader("User Login")

        email = st.text_input("Gmail")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            login_user(email, password)

# ----------------------------
# DASHBOARD AFTER LOGIN
# ----------------------------

else:

    st.title("🛡️ IoT Security Monitoring Dashboard")

    st.sidebar.success(f"Welcome {st.session_state.user}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # ----------------------------
    # SYSTEM STATUS
    # ----------------------------

    col1, col2 = st.columns(2)

    col1.metric("System Status", "ACTIVE")
    col2.metric("Monitoring Engine", "RUNNING")

    # ----------------------------
    # FETCH ALERTS
    # ----------------------------

    alerts = list(alerts_collection.find())

    st.subheader("🚨 Threat Summary")

    alert_count = len(alerts)

    col3, col4 = st.columns(2)

    col3.metric("Total Alerts", alert_count)

    if alert_count > 5:
        col4.metric("Risk Level", "HIGH")
    elif alert_count > 2:
        col4.metric("Risk Level", "MEDIUM")
    else:
        col4.metric("Risk Level", "LOW")

    # ----------------------------
    # ALERT DISPLAY
    # ----------------------------

    st.subheader("⚠️ Threat Alerts")

    if alerts:
        for a in alerts:
            st.error(a["alert"])
    else:
        st.success("No threats detected")

    # ----------------------------
    # DEVICE STATUS
    # ----------------------------

    st.subheader("📡 IoT Device Status")

    data = {
        "Device": ["Camera", "Door Lock", "Sensor", "Router"],
        "IP": ["192.168.1.10", "192.168.1.20", "192.168.1.30", "192.168.1.1"],
        "Risk Score": [80, 30, 10, 60],
        "Status": ["Monitoring", "Monitoring", "Monitoring", "Monitoring"]
    }

    df = pd.DataFrame(data)

    st.dataframe(df, use_container_width=True)

    # ----------------------------
    # RISK GRAPH
    # ----------------------------

    st.subheader("📊 Risk Analysis")

    st.bar_chart(df.set_index("Device")["Risk Score"])

    # ----------------------------
    # NETWORK TRAFFIC
    # ----------------------------

    st.subheader("🌐 Network Traffic Overview")

    traffic_data = {
        "Packets": [120, 340, 560, 220, 430],
        "Time": ["10:00", "10:05", "10:10", "10:15", "10:20"]
    }

    traffic_df = pd.DataFrame(traffic_data)

    st.line_chart(traffic_df["Packets"])

    # ----------------------------
    # REFRESH
    # ----------------------------

    if st.button("🔄 Refresh Dashboard"):
        st.rerun()
