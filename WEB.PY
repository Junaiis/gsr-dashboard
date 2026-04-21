# ==============================
# IMPORTS
# ==============================
import streamlit as st
import pandas as pd
import plotly.express as px

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="FY Sales Dashboard", layout="wide")

# ==============================
# LOAD DATA
# ==============================
@st.cache_data
def load_data():
    df = pd.read_excel(r"C:\Users\HP\Downloads\WEB DASHBOARD\FY 2025_2026.xlsx")
    return df

df = load_data()

# ==============================
# SIDEBAR FILTERS
# ==============================
st.sidebar.title("🔍 Filters")

salespersons = st.sidebar.multiselect(
    "Select Salesperson",
    df["Sales person"].unique(),
    default=df["Sales person"].unique()
)

districts = st.sidebar.multiselect(
    "Select District",
    df["District"].unique(),
    default=df["District"].unique()
)

filtered_df = df[
    (df["Sales person"].isin(salespersons)) &
    (df["District"].isin(districts))
]

# ==============================
# KPI SECTION
# ==============================
st.title("🚀 FY 2025-2026 Sales Dashboard")

total_sales = filtered_df["FY Total"].sum()
avg_sales = filtered_df["FY Total"].mean()
top_person = filtered_df.sort_values("FY Total", ascending=False).iloc[0]["Sales person"]

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total FY Sales", f"{total_sales:.2f}")
col2.metric("📊 Avg Sales", f"{avg_sales:.2f}")
col3.metric("🏆 Top Performer", top_person)

# ==============================
# MONTHLY TREND
# ==============================
st.subheader("📈 Monthly Sales Trend")

months = ["April","May","June","July","August","September",
          "October","November","December","January","February","March"]

monthly_data = filtered_df[months].sum().reset_index()
monthly_data.columns = ["Month", "Sales"]

fig_line = px.line(monthly_data, x="Month", y="Sales", markers=True)
st.plotly_chart(fig_line, use_container_width=True)

# ==============================
# QUARTERLY ANALYSIS
# ==============================
st.subheader("📊 Quarterly Performance")

q_data = filtered_df[["Q1","Q2","Q3","Q4"]].sum().reset_index()
q_data.columns = ["Quarter", "Sales"]

fig_bar = px.bar(q_data, x="Quarter", y="Sales", color="Quarter")
st.plotly_chart(fig_bar, use_container_width=True)

# ==============================
# TOP & BOTTOM PERFORMERS
# ==============================
st.subheader("🏆 Top 5 Performers")

top5 = filtered_df.sort_values("FY Total", ascending=False).head(5)

fig_top = px.bar(top5, x="Sales person", y="FY Total", color="Sales person")
st.plotly_chart(fig_top, use_container_width=True)

st.subheader("⚠️ Bottom 5 Performers")

bottom5 = filtered_df.sort_values("FY Total").head(5)

fig_bottom = px.bar(bottom5, x="Sales person", y="FY Total", color="Sales person")
st.plotly_chart(fig_bottom, use_container_width=True)

# ==============================
# DISTRICT ANALYSIS
# ==============================
st.subheader("🌍 District-wise Performance")

district_data = filtered_df.groupby("District")["FY Total"].sum().reset_index()

fig_dist = px.pie(district_data, names="District", values="FY Total")
st.plotly_chart(fig_dist, use_container_width=True)

# ==============================
# HEATMAP
# ==============================
st.subheader("🔥 Monthly Heatmap")

heatmap_data = filtered_df.set_index("Sales person")[months]

fig_heat = px.imshow(heatmap_data, aspect="auto")
st.plotly_chart(fig_heat, use_container_width=True)

# ==============================
# DATA TABLE
# ==============================
st.subheader("📋 Full Data")

st.dataframe(filtered_df, use_container_width=True)

# ==============================
# DOWNLOAD
# ==============================
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇ Download Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)