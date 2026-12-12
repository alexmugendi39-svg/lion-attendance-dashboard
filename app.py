import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard Attendance - Lion High School", layout="wide")

# --- Load data ---
@st.cache_data
def load_data():
    df = pd.read_csv("attendance_data.csv")
    df["date"] = pd.to_datetime(df["date"])
    df["attendance_rate"] = df["present"] / df["total_students"] * 100
    return df

df = load_data()

# --- Title + Description (STEP 3 - English) ---
st.title("School Attendance Dashboard")
st.caption("Lion High School - Pricipal view")
st.write(""" Track students attendance by class and date. Use the filters on the left to explore a specific class or day.Last upload Friday 11 December 2026 at 08:30""")


# --- Filters (STEP 2) ---
st.sidebar.header("Filters")
classes = ["All classes"] + sorted(df["class"].unique().tolist())
selected_class = st.sidebar.selectbox("select classes", classes)

dates = ["All dates"] + sorted(df["date"].dt.strftime("%Y-%m-%d").unique().tolist())
selected_date = st.sidebar.selectbox("select dates", dates)

filtered = df.copy()
if selected_class != "All classes":
    filtered = filtered[filtered["class"] == selected_class]
if selected_date != "All dates":
    filtered = filtered[filtered["date"].dt.strftime("%Y-%m-%d") == selected_date]

# --- KPI Cards ---
total_present = int(filtered["present"].sum())
total_absent = int(filtered["absent"].sum())
total_students = int(filtered["total_students"].sum())
avg_rate = (total_present / total_students * 100) if total_students > 0 else 0

k1, k2, k3 = st.columns(3)
k1.metric("Total Present", f"{total_present:,}")
k2.metric("Total Absent", f"{total_absent:,}")
k3.metric("Attendance Rate", f"{avg_rate:.1f}%")

st.divider()

# --- Chart 1: Trend by  day (Principal check first) ---
st.subheader("1. Attendance Trend by day")
daily = filtered.groupby("date")["attendance_rate"].mean()
st.line_chart(daily)

# --- Chart 2: Attendance by class ---
st.subheader("2. Attendance by class")
by_class = filtered.groupby("class")["attendance_rate"].mean().sort_values(ascending=False)
st.bar_chart(by_class)

# --- Chart 3: Absent by class ---
st.subheader("3. Absent by class")
absent_by_class = filtered.groupby("class")["absent"].sum().sort_values(ascending=False)
st.bar_chart(absent_by_class)

st.caption("Attendance Dashboard for Lion High School. Data assessed every day.")
