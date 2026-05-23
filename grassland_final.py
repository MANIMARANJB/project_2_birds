import streamlit as st
import pymysql
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Bird Grassland Dashboard", layout="wide")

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
    query = "SELECT * FROM Bird_GLAND"
    df = pd.read_sql(query, conn)
    conn.close()
    return df


df = load_data()

# ---------------- CLEANING ----------------
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔎 Filters")


plot_filter = st.sidebar.multiselect(
    "Select Plot Name",
    df["Plot_Name"].dropna().unique()
)

species_filter = st.sidebar.multiselect(
    "Select Species",
    df["Common_Name"].unique()
)

observer_filter = st.sidebar.multiselect(
    "Select Observer",
    df["Observer"].dropna().unique()
)

# Apply filters
filtered_df = df.copy()


if plot_filter:
    filtered_df = filtered_df[filtered_df["Plot_Name"].isin(plot_filter)]

if species_filter:
    filtered_df = filtered_df[filtered_df["Common_Name"].isin(species_filter)]

if observer_filter:
    filtered_df = filtered_df[filtered_df["Observer"].isin(observer_filter)]

# ---------------- TITLE ----------------
st.title("🦅 Bird Grassland Analysis Dashboard")
st.markdown("Interactive insights from bird survey dataset")

# ---------------- METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(filtered_df))
col2.metric("Unique Species", filtered_df["Common_Name"].nunique())
col3.metric("Observers", filtered_df["Observer"].nunique())
col4.metric("Plots", filtered_df["Plot_Name"].nunique())

st.divider()

# ---------------- DATA PREVIEW ----------------
with st.expander("📊 View Raw Data"):
    st.dataframe(filtered_df)


# ---------------- TOP SPECIES ----------------
st.subheader("🐦 Top Observed Species")

top_species = (
    filtered_df["Common_Name"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_species.columns = ["Species", "Count"]

fig2 = px.bar(
    top_species,
    x="Species",
    y="Count",
    title="Top 10 Bird Species Observed"
)
st.plotly_chart(fig2, use_container_width=True)

# ---------------- 2. SITE ANALYSIS ----------------
st.subheader("📍 Plot-wise Observation Distribution")

site_counts = (
    filtered_df["Plot_Name"]
    .value_counts()
    .reset_index()
)
site_counts.columns = ["Plot", "Observations"]

fig2 = px.pie(
    site_counts,
    names="Plot",
    values="Observations",
    hole=0.4,
    title="Observations by plot"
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


# ---------------- ENVIRONMENT INSIGHTS ----------------
st.subheader("🌦️ Environmental Conditions")

env_col1, env_col2 = st.columns(2)

with env_col1:
    fig5 = px.histogram(
        filtered_df,
        x="Temperature",
        nbins=30,
        title="Temperature Distribution"
    )
    st.plotly_chart(fig5, use_container_width=True)

with env_col2:
    fig6 = px.histogram(
        filtered_df,
        x="Humidity",
        nbins=30,
        title="Humidity Distribution"
    )
    st.plotly_chart(fig6, use_container_width=True)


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


# ---------------- OBSERVER ANALYSIS ----------------
st.subheader("👤 Observer Activity")

observer_counts = filtered_df["Observer"].value_counts().head(10).reset_index()
observer_counts.columns = ["Observer", "Count"]

fig7 = px.bar(
    observer_counts,
    x="Observer",
    y="Count",
    title="Top Observers"
)
st.plotly_chart(fig7, use_container_width=True)

