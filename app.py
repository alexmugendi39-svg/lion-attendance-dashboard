import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashibodi ya Mahudhurio - Lion High School", layout="wide")

# --- Load data ---
@st.cache_data
def load_data():
    df = pd.read_csv("attendance_data.csv")
    df["date"] = pd.to_datetime(df["date"])
    df["attendance_rate"] = df["present"] / df["total_students"] * 100
    return df

df = load_data()

# --- Title + Description (STEP 3 - Kiswahili) ---
st.title("Dashibodi ya Mahudhurio ya Wanafunzi")
st.caption("Lion High School - Mtazamo wa Principal")
st.write("""
Fuatilia mahudhurio ya wanafunzi kwa darasa na tarehe.
Tumia vichungi upande wa kushoto kuchagua darasa au siku unayotaka kuona.
Imesasishwa mwisho: Ijumaa 11 Desemba 2026 saa 08:30.
""")

# --- Filters (STEP 2) ---
st.sidebar.header("Vichungi")
classes = ["Madarsa Yote"] + sorted(df["class"].unique().tolist())
selected_class = st.sidebar.selectbox("Chagua Darasa", classes)

dates = ["Tarehe Zote"] + sorted(df["date"].dt.strftime("%Y-%m-%d").unique().tolist())
selected_date = st.sidebar.selectbox("Chagua Tarehe", dates)

filtered = df.copy()
if selected_class != "Madarsa Yote":
    filtered = filtered[filtered["class"] == selected_class]
if selected_date != "Tarehe Zote":
    filtered = filtered[filtered["date"].dt.strftime("%Y-%m-%d") == selected_date]

# --- KPI Cards ---
total_present = int(filtered["present"].sum())
total_absent = int(filtered["absent"].sum())
total_students = int(filtered["total_students"].sum())
avg_rate = (total_present / total_students * 100) if total_students > 0 else 0

k1, k2, k3 = st.columns(3)
k1.metric("Waliokuwepo", f"{total_present:,}")
k2.metric("Hawakuwepo", f"{total_absent:,}")
k3.metric("Wastani wa Mahudhurio", f"{avg_rate:.1f}%")

st.divider()

# --- Chart 1: Trend kwa siku (Principal anaangalia kwanza) ---
st.subheader("1. Mwenendo wa Mahudhurio kwa Siku")
daily = filtered.groupby("date")["attendance_rate"].mean()
st.line_chart(daily)

# --- Chart 2: Mahudhurio kwa Darasa ---
st.subheader("2. Mahudhurio kwa Darasa")
by_class = filtered.groupby("class")["attendance_rate"].mean().sort_values(ascending=False)
st.bar_chart(by_class)

# --- Chart 3: Hawakuwepo kwa Darasa ---
st.subheader("3. Hawakuwepo kwa Darasa")
absent_by_class = filtered.groupby("class")["absent"].sum().sort_values(ascending=False)
st.bar_chart(absent_by_class)

st.caption("Dashibodi hii imetengenezwa kwa Lion High School. Data inasasishwa kila siku.")
