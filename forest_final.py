import streamlit as st
import pymysql
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Bird FOREST Dashboard", layout="wide")

# ---------------- MYSQL CONNECTION ----------------
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Mani@123",
        database="project_Birds",
        port=3306
    )

@st.cache_data
def load_data():
    conn = get_connection()
    query = "SELECT * FROM Bird_FOREST"
    df = pd.read_sql(query, conn)
    conn.close()
    return df


df = load_data()

# ---------------- CLEANING ----------------
df["Common_Name"] = df["Common_Name"].fillna("Unknown")
df["Site_Name"] = df["Site_Name"].fillna("Unknown")
df["Observer"] = df["Observer"].fillna("Unknown")
df["Sex"] = df["Sex"].fillna("Unknown")

# Convert numeric safety
for col in ["Temperature", "Humidity"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Filters")

site_filter = st.sidebar.multiselect(
    "Select Site",
    df["Site_Name"].unique()
)

species_filter = st.sidebar.multiselect(
    "Select Species",
    df["Common_Name"].unique()
)

observer_filter = st.sidebar.multiselect(
    "Select Observer",
    df["Observer"].unique()
)

filtered_df = df.copy()

if site_filter:
    filtered_df = filtered_df[filtered_df["Site_Name"].isin(site_filter)]

if species_filter:
    filtered_df = filtered_df[filtered_df["Common_Name"].isin(species_filter)]

if observer_filter:
    filtered_df = filtered_df[filtered_df["Observer"].isin(observer_filter)]


# ---------------- TITLE ----------------
st.title("🐦 Bird Forest Biodiversity Dashboard")
st.markdown("Interactive insights from field observation data")

# ---------------- KPI METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(filtered_df))
col2.metric("Unique Species", filtered_df["Common_Name"].nunique())
col3.metric("Sites Covered", filtered_df["Site_Name"].nunique())
col4.metric("Observers", filtered_df["Observer"].nunique())


st.divider()

# ---------------- 1. TOP SPECIES ----------------
st.subheader("🦜 Top Observed Bird Species")

top_species = (
    filtered_df["Common_Name"]
    .value_counts()
    .head(15)
    .reset_index()
)

top_species.columns = ["Species", "Count"]

fig1 = px.bar(
    top_species,
    x="Species",
    y="Count",
    title="Most Frequently Observed Species"
)
st.plotly_chart(fig1, use_container_width=True)


# ---------------- 2. SITE ANALYSIS ----------------
st.subheader("📍 Site-wise Observation Distribution")

site_counts = (
    filtered_df["Site_Name"]
    .value_counts()
    .reset_index()
)
site_counts.columns = ["Site", "Observations"]

fig2 = px.pie(
    site_counts,
    names="Site",
    values="Observations",
    hole=0.4,
    title="Observations by Site"
)
st.plotly_chart(fig2, use_container_width=True)


# ---------------- 3. OBSERVER ACTIVITY ----------------
st.subheader("👨‍🔬 Observer Contribution")

observer_counts = (
    filtered_df["Observer"]
    .value_counts()
    .head(10)
    .reset_index()
)
observer_counts.columns = ["Observer", "Records"]

fig3 = px.bar(
    observer_counts,
    x="Observer",
    y="Records",
    title="Top Observers"
)
st.plotly_chart(fig3, use_container_width=True)


# ---------------- 4. ENVIRONMENT INSIGHTS ----------------
st.subheader("🌦 Environmental Conditions Impact")

env_df = filtered_df.dropna(subset=["Temperature", "Humidity"])

fig4 = px.scatter(
    env_df,
    x="Temperature",
    y="Humidity",
    color="Common_Name",
    title="Temperature vs Humidity (Species Distribution)",
    opacity=0.6
)
st.plotly_chart(fig4, use_container_width=True)


# ---------------- 5. SEX DISTRIBUTION ----------------
st.subheader("⚥ Sex Distribution of Birds")

sex_counts = filtered_df["Sex"].value_counts().reset_index()
sex_counts.columns = ["Sex", "Count"]

fig5 = px.pie(
    sex_counts,
    names="Sex",
    values="Count",
    title="Sex Ratio Distribution"
)
st.plotly_chart(fig5, use_container_width=True)


# ---------------- 6. CONSERVATION STATUS ----------------
st.subheader("⚠ Conservation Watchlist Insights")

watch_df = filtered_df.copy()

watch_df["PIF_Watchlist_Status"] = watch_df["PIF_Watchlist_Status"].fillna(0)
watch_df["Regional_Stewardship_Status"] = watch_df["Regional_Stewardship_Status"].fillna(0)

watch_counts = pd.DataFrame({
    "PIF Watchlist": [watch_df["PIF_Watchlist_Status"].sum()],
    "Regional Stewardship": [watch_df["Regional_Stewardship_Status"].sum()]
})

fig6 = px.bar(
    watch_counts.T.reset_index(),
    x="index",
    y=0,
    title="Conservation Alerts Count",
    labels={"index": "Category", "0": "Count"}
)

st.plotly_chart(fig6, use_container_width=True)


# ---------------- RAW DATA ----------------
with st.expander("📊 View Raw Data"):
    st.dataframe(filtered_df)