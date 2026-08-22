import streamlit as st
import pandas as pd
import pymysql
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Bird Habitat Analytics",
    page_icon="🐦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# PROFESSIONAL LIGHT THEME
# ============================================================

st.markdown("""
<style>

/* ---------- MAIN APP ---------- */

.stApp {
    background-color: #F5F7FA;
    color: #172B4D;
}

.main .block-container {
    padding-top: 1.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1500px;
}

/* ---------- SIDEBAR ---------- */

section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}

section[data-testid="stSidebar"] * {
    color: #172B4D !important;
}

/* ---------- TITLES ---------- */

h1 {
    color: #173B65 !important;
    font-weight: 700 !important;
}

h2 {
    color: #173B65 !important;
    font-weight: 700 !important;
}

h3 {
    color: #244A73 !important;
    font-weight: 650 !important;
}

/* ---------- NORMAL TEXT ---------- */

p, label, span {
    color: #334E68;
}

/* ---------- SELECTBOX ---------- */

div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] span {
    color: #172B4D !important;
}

/* ---------- MULTISELECT ---------- */

div[data-baseweb="select"] input {
    color: #172B4D !important;
}

/* ---------- RADIO ---------- */

div[role="radiogroup"] label {
    color: #243B53 !important;
}

/* ---------- METRIC CARDS ---------- */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 18px 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #627D98 !important;
}

[data-testid="stMetricValue"] {
    color: #173B65 !important;
    font-weight: 700 !important;
}

/* ---------- DIVIDER ---------- */

hr {
    border: none;
    border-top: 1px solid #D9E2EC;
}

/* ---------- BUTTON ---------- */

.stButton > button {
    background-color: #173B65;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.5rem 1rem;
}

.stButton > button:hover {
    background-color: #244A73;
    color: white;
}

/* ---------- EXPANDER ---------- */

.streamlit-expanderHeader {
    background-color: #FFFFFF;
    color: #173B65 !important;
    border-radius: 8px;
}

/* ---------- DATAFRAME ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}

/* ---------- INFO BOX ---------- */

div[data-testid="stAlert"] {
    border-radius: 8px;
}

/* ---------- SIDEBAR HEADINGS ---------- */

.sidebar-title {
    font-size: 23px;
    font-weight: 700;
    color: #173B65;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    font-size: 13px;
    color: #627D98;
    margin-bottom: 20px;
}

/* ---------- SECTION HEADER ---------- */

.section-header {
    font-size: 22px;
    font-weight: 700;
    color: #173B65;
    margin-top: 15px;
    margin-bottom: 8px;
}

/* ---------- SMALL INFO ---------- */

.small-info {
    font-size: 13px;
    color: #627D98;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():

    return pymysql.connect(
        host="localhost",
        user="root",
        password="Mani@123",
        port=3306,
        database="project_Birds_species"
    )


@st.cache_data(ttl=600)
def fetch_table(query):

    conn = get_connection()

    try:
        df = pd.read_sql(query, conn)
    finally:
        conn.close()

    return df


# ============================================================
# LOAD DATA
# ============================================================

FOREST_TABLE = "forest"
GRASSLAND_TABLE = "BIRD_GRASSLAND"


@st.cache_data(ttl=600)
def load_data(table_name):

    query = f"SELECT * FROM `{table_name}`"

    return fetch_table(query)


# ============================================================
# SAFE DATA LOADING
# ============================================================

try:

    forest_df = load_data(FOREST_TABLE)
    grassland_df = load_data(GRASSLAND_TABLE)

except Exception as e:

    st.error("Unable to load data from MySQL.")

    st.warning(
        "Please check that the database name and table names are correct."
    )

    st.code(str(e))

    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

def prepare_data(df):

    df = df.copy()

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

    if "Temperature" in df.columns:
        df["Temperature"] = pd.to_numeric(
            df["Temperature"],
            errors="coerce"
        )

    if "Humidity" in df.columns:
        df["Humidity"] = pd.to_numeric(
            df["Humidity"],
            errors="coerce"
        )

    if "Observation_Duration_Min" in df.columns:
        df["Observation_Duration_Min"] = pd.to_numeric(
            df["Observation_Duration_Min"],
            errors="coerce"
        )

    return df


forest_df = prepare_data(forest_df)
grassland_df = prepare_data(grassland_df)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_column(df, name):

    return name if name in df.columns else None


def safe_unique(df, column):

    if column not in df.columns:
        return []

    return sorted(
        df[column]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )


def format_number(value):

    return f"{value:,.0f}"


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🐦 BIRD INSIGHTS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">'
        'Interactive Bird Habitat Analytics'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    # --------------------------------------------------------
    # DATASET SELECTION
    # --------------------------------------------------------

    st.markdown("### 📂 Dataset")

    dataset_choice = st.radio(
        "Select Dataset",
        [
            "🌲 Forest",
            "🌾 Grassland",
            "🔄 Compare Habitats"
        ],
        index=0
    )

    st.divider()


# ============================================================
# COMPARISON PAGE
# ============================================================

if dataset_choice == "🔄 Compare Habitats":

    st.title("🐦 Bird Habitat Analytics")

    st.caption(
        "Professional comparison of bird observations across Forest and Grassland habitats"
    )

    st.divider()

    # --------------------------------------------------------
    # COMPARISON METRICS
    # --------------------------------------------------------

    forest_obs = len(forest_df)
    grass_obs = len(grassland_df)

    forest_species = (
        forest_df["Common_Name"].nunique()
        if "Common_Name" in forest_df.columns
        else 0
    )

    grass_species = (
        grassland_df["Common_Name"].nunique()
        if "Common_Name" in grassland_df.columns
        else 0
    )

    forest_sites = (
        forest_df["Site_Name"].nunique()
        if "Site_Name" in forest_df.columns
        else 0
    )

    grass_sites = (
        grassland_df["Site_Name"].nunique()
        if "Site_Name" in grassland_df.columns
        else 0
    )

    st.markdown(
        '<div class="section-header">📊 Habitat Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "🌲 Forest Observations",
            format_number(forest_obs)
        )

    with c2:
        st.metric(
            "🌾 Grassland Observations",
            format_number(grass_obs)
        )

    with c3:
        st.metric(
            "🐦 Forest Species",
            format_number(forest_species)
        )

    with c4:
        st.metric(
            "🐦 Grassland Species",
            format_number(grass_species)
        )

    st.divider()

    # --------------------------------------------------------
    # OBSERVATION COMPARISON
    # --------------------------------------------------------

    comparison_df = pd.DataFrame({
        "Habitat": ["Forest", "Grassland"],
        "Observations": [forest_obs, grass_obs],
        "Species": [forest_species, grass_species],
        "Sites": [forest_sites, grass_sites]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            comparison_df,
            x="Habitat",
            y="Observations",
            text="Observations",
            title="Observation Volume by Habitat"
        )

        fig.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            comparison_df,
            x="Habitat",
            y="Species",
            text="Species",
            title="Species Diversity by Habitat"
        )

        fig.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------------------------------------
    # TEMPERATURE COMPARISON
    # --------------------------------------------------------

    if (
        "Temperature" in forest_df.columns
        and "Temperature" in grassland_df.columns
    ):

        temp_df = pd.DataFrame({
            "Forest": forest_df["Temperature"],
            "Grassland": grassland_df["Temperature"]
        })

        temp_long = temp_df.melt(
            var_name="Habitat",
            value_name="Temperature"
        ).dropna()

        fig = px.box(
            temp_long,
            x="Habitat",
            y="Temperature",
            title="Temperature Distribution by Habitat"
        )

        fig.update_layout(
            template="plotly_white",
            height=450,
            yaxis_title="Temperature"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------------------------------------
    # TOP SPECIES COMPARISON
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-header">🐦 Top Species Comparison</div>',
        unsafe_allow_html=True
    )

    def top_species(df, habitat):

        if "Common_Name" not in df.columns:
            return pd.DataFrame()

        result = (
            df["Common_Name"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        result.columns = [
            "Common_Name",
            "Observations"
        ]

        result["Habitat"] = habitat

        return result


    top_forest = top_species(
        forest_df,
        "Forest"
    )

    top_grass = top_species(
        grassland_df,
        "Grassland"
    )

    combined_species = pd.concat(
        [top_forest, top_grass],
        ignore_index=True
    )

    fig = px.bar(
        combined_species,
        x="Observations",
        y="Common_Name",
        color="Habitat",
        orientation="h",
        title="Top 10 Species by Habitat",
        barmode="group"
    )

    fig.update_layout(
        template="plotly_white",
        height=550,
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.stop()


# ============================================================
# SELECT ACTIVE DATASET
# ============================================================

if dataset_choice == "🌲 Forest":

    df = forest_df
    habitat_name = "Forest"
    habitat_icon = "🌲"

else:

    df = grassland_df
    habitat_name = "Grassland"
    habitat_icon = "🌾"


# ============================================================
# MAIN HEADER
# ============================================================

st.title("🐦 Bird Habitat Analytics")

st.caption(
    f"Interactive monitoring dashboard • {habitat_icon} {habitat_name} Habitat"
)

st.divider()


# ============================================================
# FILTERS
# ============================================================

st.sidebar.markdown("### 🔎 Filters")

filtered_df = df.copy()


# ------------------------------------------------------------
# ADMINISTRATIVE UNIT
# ------------------------------------------------------------

if "Admin_Unit_Code" in df.columns:

    admin_values = safe_unique(
        df,
        "Admin_Unit_Code"
    )

    selected_admin = st.sidebar.multiselect(
        "Administrative Unit",
        admin_values,
        placeholder="Choose administrative unit"
    )

    if selected_admin:

        filtered_df = filtered_df[
            filtered_df["Admin_Unit_Code"]
            .astype(str)
            .isin(selected_admin)
        ]


# ------------------------------------------------------------
# SITE
# ------------------------------------------------------------

if "Site_Name" in df.columns:

    site_values = safe_unique(
        filtered_df,
        "Site_Name"
    )

    selected_sites = st.sidebar.multiselect(
        "Site",
        site_values,
        placeholder="Choose site"
    )

    if selected_sites:

        filtered_df = filtered_df[
            filtered_df["Site_Name"]
            .astype(str)
            .isin(selected_sites)
        ]


# ------------------------------------------------------------
# BIRD SPECIES
# ------------------------------------------------------------

if "Common_Name" in df.columns:

    species_values = safe_unique(
        filtered_df,
        "Common_Name"
    )

    selected_species = st.sidebar.multiselect(
        "Bird Species",
        species_values,
        placeholder="Choose species"
    )

    if selected_species:

        filtered_df = filtered_df[
            filtered_df["Common_Name"]
            .astype(str)
            .isin(selected_species)
        ]


# ------------------------------------------------------------
# IDENTIFICATION METHOD
# ------------------------------------------------------------

if "ID_Method" in df.columns:

    id_values = safe_unique(
        filtered_df,
        "ID_Method"
    )

    selected_id = st.sidebar.multiselect(
        "Identification Method",
        id_values,
        placeholder="Choose method"
    )

    if selected_id:

        filtered_df = filtered_df[
            filtered_df["ID_Method"]
            .astype(str)
            .isin(selected_id)
        ]


# ------------------------------------------------------------
# DISTANCE
# ------------------------------------------------------------

if "Distance" in df.columns:

    distance_values = safe_unique(
        filtered_df,
        "Distance"
    )

    selected_distance = st.sidebar.multiselect(
        "Observation Distance",
        distance_values,
        placeholder="Choose distance"
    )

    if selected_distance:

        filtered_df = filtered_df[
            filtered_df["Distance"]
            .astype(str)
            .isin(selected_distance)
        ]


# ------------------------------------------------------------
# SKY CONDITION
# ------------------------------------------------------------

if "Sky" in df.columns:

    sky_values = safe_unique(
        filtered_df,
        "Sky"
    )

    selected_sky = st.sidebar.multiselect(
        "Sky Condition",
        sky_values,
        placeholder="Choose sky condition"
    )

    if selected_sky:

        filtered_df = filtered_df[
            filtered_df["Sky"]
            .astype(str)
            .isin(selected_sky)
        ]


# ------------------------------------------------------------
# WIND
# ------------------------------------------------------------

if "Wind" in df.columns:

    wind_values = safe_unique(
        filtered_df,
        "Wind"
    )

    selected_wind = st.sidebar.multiselect(
        "Wind Condition",
        wind_values,
        placeholder="Choose wind"
    )

    if selected_wind:

        filtered_df = filtered_df[
            filtered_df["Wind"]
            .astype(str)
            .isin(selected_wind)
        ]


# ------------------------------------------------------------
# DISTURBANCE
# ------------------------------------------------------------

if "Disturbance" in df.columns:

    disturbance_values = safe_unique(
        filtered_df,
        "Disturbance"
    )

    selected_disturbance = st.sidebar.multiselect(
        "Disturbance",
        disturbance_values,
        placeholder="Choose disturbance"
    )

    if selected_disturbance:

        filtered_df = filtered_df[
            filtered_df["Disturbance"]
            .astype(str)
            .isin(selected_disturbance)
        ]


# ------------------------------------------------------------
# TEMPERATURE RANGE
# ------------------------------------------------------------

if "Temperature" in df.columns:

    temp_min = float(
        df["Temperature"].min()
    )

    temp_max = float(
        df["Temperature"].max()
    )

    if temp_min < temp_max:

        temp_range = st.sidebar.slider(
            "Temperature Range",
            min_value=temp_min,
            max_value=temp_max,
            value=(temp_min, temp_max),
            step=0.1
        )

        filtered_df = filtered_df[
            filtered_df["Temperature"].between(
                temp_range[0],
                temp_range[1]
            )
        ]


# ------------------------------------------------------------
# HUMIDITY RANGE
# ------------------------------------------------------------

if "Humidity" in df.columns:

    humidity_min = float(
        df["Humidity"].min()
    )

    humidity_max = float(
        df["Humidity"].max()
    )

    if humidity_min < humidity_max:

        humidity_range = st.sidebar.slider(
            "Humidity Range",
            min_value=humidity_min,
            max_value=humidity_max,
            value=(humidity_min, humidity_max),
            step=0.5
        )

        filtered_df = filtered_df[
            filtered_df["Humidity"].between(
                humidity_range[0],
                humidity_range[1]
            )
        ]


# ============================================================
# RESET FILTERS
# ============================================================

st.sidebar.divider()

st.sidebar.caption(
    f"Showing {len(filtered_df):,} of {len(df):,} observations"
)

if st.sidebar.button("🔄 Reset Filters"):

    st.cache_data.clear()

    st.rerun()


# ============================================================
# NO DATA CHECK
# ============================================================

if filtered_df.empty:

    st.warning(
        "No observations match the selected filters."
    )

    st.stop()


# ============================================================
# OVERVIEW
# ============================================================

st.markdown(
    '<div class="section-header">📊 Overview</div>',
    unsafe_allow_html=True
)

observations = len(filtered_df)

species_count = (
    filtered_df["Common_Name"].nunique()
    if "Common_Name" in filtered_df.columns
    else 0
)

site_count = (
    filtered_df["Site_Name"].nunique()
    if "Site_Name" in filtered_df.columns
    else 0
)

plot_count = (
    filtered_df["Plot_Name"].nunique()
    if "Plot_Name" in filtered_df.columns
    else 0
)

avg_temperature = (
    filtered_df["Temperature"].mean()
    if "Temperature" in filtered_df.columns
    else None
)

avg_humidity = (
    filtered_df["Humidity"].mean()
    if "Humidity" in filtered_df.columns
    else None
)


c1, c2, c3, c4, c5, c6 = st.columns(6)

with c1:

    st.metric(
        "Observations",
        f"{observations:,}"
    )

with c2:

    st.metric(
        "Bird Species",
        f"{species_count:,}"
    )

with c3:

    st.metric(
        "Sites",
        f"{site_count:,}"
    )

with c4:

    st.metric(
        "Plots",
        f"{plot_count:,}"
    )

with c5:

    if avg_temperature is not None:

        st.metric(
            "Avg Temperature",
            f"{avg_temperature:.1f} °C"
        )

with c6:

    if avg_humidity is not None:

        st.metric(
            "Avg Humidity",
            f"{avg_humidity:.1f}%"
        )


st.divider()


# ============================================================
# SPECIES & LOCATION INSIGHTS
# ============================================================

st.markdown(
    '<div class="section-header">🐦 Species & Location Insights</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# TOP SPECIES
# ------------------------------------------------------------

with col1:

    if "Common_Name" in filtered_df.columns:

        species_count_df = (
            filtered_df["Common_Name"]
            .value_counts()
            .head(15)
            .reset_index()
        )

        species_count_df.columns = [
            "Common_Name",
            "Observation_Count"
        ]

        fig = px.bar(
            species_count_df.sort_values(
                "Observation_Count"
            ),
            x="Observation_Count",
            y="Common_Name",
            orientation="h",
            text="Observation_Count",
            title="Top 15 Bird Species"
        )

        fig.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=550,
            margin=dict(l=20, r=40, t=60, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ------------------------------------------------------------
# ADMIN UNIT DONUT
# ------------------------------------------------------------

with col2:

    if "Admin_Unit_Code" in filtered_df.columns:

        admin_df = (
            filtered_df["Admin_Unit_Code"]
            .value_counts()
            .reset_index()
        )

        admin_df.columns = [
            "Admin_Unit_Code",
            "Observation_Count"
        ]

        fig = px.pie(
            admin_df,
            names="Admin_Unit_Code",
            values="Observation_Count",
            hole=0.55,
            title="Observation Distribution by Administrative Unit"
        )

        fig.update_layout(
            template="plotly_white",
            height=550
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# OBSERVATION METHOD & DISTANCE
# ============================================================

st.markdown(
    '<div class="section-header">🔍 Observation Methods</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)


# ------------------------------------------------------------
# ID METHOD
# ------------------------------------------------------------

with col1:

    if "ID_Method" in filtered_df.columns:

        method_df = (
            filtered_df["ID_Method"]
            .value_counts()
            .reset_index()
        )

        method_df.columns = [
            "ID_Method",
            "Observation_Count"
        ]

        fig = px.pie(
            method_df,
            names="ID_Method",
            values="Observation_Count",
            hole=0.45,
            title="Identification Method"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ------------------------------------------------------------
# DISTANCE
# ------------------------------------------------------------

with col2:

    if "Distance" in filtered_df.columns:

        distance_df = (
            filtered_df["Distance"]
            .value_counts()
            .reset_index()
        )

        distance_df.columns = [
            "Distance",
            "Observation_Count"
        ]

        fig = px.funnel(
            distance_df,
            y="Distance",
            x="Observation_Count",
            title="Observation Distance"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ------------------------------------------------------------
# SEX
# ------------------------------------------------------------

with col3:

    if "Sex" in filtered_df.columns:

        sex_df = (
            filtered_df["Sex"]
            .value_counts()
            .reset_index()
        )

        sex_df.columns = [
            "Sex",
            "Observation_Count"
        ]

        fig = px.pie(
            sex_df,
            names="Sex",
            values="Observation_Count",
            hole=0.5,
            title="Sex Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# ENVIRONMENTAL CONDITIONS
# ============================================================

st.markdown(
    '<div class="section-header">🌤 Environmental Conditions</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# SKY
# ------------------------------------------------------------

with col1:

    if "Sky" in filtered_df.columns:

        sky_df = (
            filtered_df["Sky"]
            .value_counts()
            .reset_index()
        )

        sky_df.columns = [
            "Sky",
            "Observation_Count"
        ]

        fig = px.pie(
            sky_df,
            names="Sky",
            values="Observation_Count",
            hole=0.45,
            title="Sky Condition Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ------------------------------------------------------------
# WIND
# ------------------------------------------------------------

with col2:

    if "Wind" in filtered_df.columns:

        wind_df = (
            filtered_df["Wind"]
            .value_counts()
            .reset_index()
        )

        wind_df.columns = [
            "Wind",
            "Observation_Count"
        ]

        fig = px.bar(
            wind_df.sort_values(
                "Observation_Count"
            ),
            x="Observation_Count",
            y="Wind",
            orientation="h",
            title="Wind Condition Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=450,
            margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# TEMPERATURE & HUMIDITY
# ============================================================

st.markdown(
    '<div class="section-header">🌡 Weather Analysis</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# TEMPERATURE DISTRIBUTION
# ------------------------------------------------------------

with col1:

    if "Temperature" in filtered_df.columns:

        fig = px.histogram(
            filtered_df,
            x="Temperature",
            nbins=30,
            marginal="box",
            title="Temperature Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ------------------------------------------------------------
# HUMIDITY DISTRIBUTION
# ------------------------------------------------------------

with col2:

    if "Humidity" in filtered_df.columns:

        fig = px.histogram(
            filtered_df,
            x="Humidity",
            nbins=30,
            marginal="box",
            title="Humidity Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# TEMPERATURE VS HUMIDITY
# ============================================================

if (
    "Temperature" in filtered_df.columns
    and "Humidity" in filtered_df.columns
):

    st.markdown(
        '<div class="section-header">🌡 Temperature vs Humidity</div>',
        unsafe_allow_html=True
    )

    fig = px.scatter(
        filtered_df,
        x="Temperature",
        y="Humidity",
        color="Common_Name"
        if "Common_Name" in filtered_df.columns
        else None,
        hover_data=[
            col
            for col in [
                "Admin_Unit_Code",
                "Site_Name",
                "Plot_Name",
                "Common_Name"
            ]
            if col in filtered_df.columns
        ],
        title="Temperature and Humidity Relationship"
    )

    fig.update_layout(
        template="plotly_white",
        height=550,
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# DISTURBANCE ANALYSIS
# ============================================================

if "Disturbance" in filtered_df.columns:

    st.markdown(
        '<div class="section-header">⚠️ Disturbance Analysis</div>',
        unsafe_allow_html=True
    )

    disturbance_df = (
        filtered_df["Disturbance"]
        .value_counts()
        .reset_index()
    )

    disturbance_df.columns = [
        "Disturbance",
        "Observation_Count"
    ]

    fig = px.bar(
        disturbance_df,
        x="Disturbance",
        y="Observation_Count",
        text="Observation_Count",
        title="Impact of Disturbance on Bird Counts"
    )

    fig.update_traces(
        texttemplate="%{text:,}",
        textposition="outside"
    )

    fig.update_layout(
        template="plotly_white",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# EXTENDED OBSERVATION
# ============================================================

if "Extended_Observation" in filtered_df.columns:

    st.markdown(
        '<div class="section-header">⏱ Observation Duration</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        duration_df = (
            filtered_df[
                "Observation_Duration_Min"
            ]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        duration_df.columns = [
            "Duration",
            "Observations"
        ]

        fig = px.bar(
            duration_df,
            x="Duration",
            y="Observations",
            text="Observations",
            title="Observation Duration"
        )

        fig.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        extended_df = (
            filtered_df[
                "Extended_Observation"
            ]
            .value_counts()
            .reset_index()
        )

        extended_df.columns = [
            "Extended_Observation",
            "Observation_Count"
        ]

        extended_df["Extended_Observation"] = (
            extended_df[
                "Extended_Observation"
            ]
            .map({
                True: "Extended",
                False: "Standard"
            })
        )

        fig = px.pie(
            extended_df,
            names="Extended_Observation",
            values="Observation_Count",
            hole=0.5,
            title="Standard vs Extended Observations"
        )

        fig.update_layout(
            template="plotly_white",
            height=420
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# TOP PLOTS
# ============================================================

if "Plot_Name" in filtered_df.columns:

    st.markdown(
        '<div class="section-header">📍 Observation Hotspots</div>',
        unsafe_allow_html=True
    )

    plot_df = (
        filtered_df["Plot_Name"]
        .value_counts()
        .head(15)
        .reset_index()
    )

    plot_df.columns = [
        "Plot_Name",
        "Observation_Count"
    ]

    fig = px.bar(
        plot_df.sort_values(
            "Observation_Count"
        ),
        x="Observation_Count",
        y="Plot_Name",
        orientation="h",
        text="Observation_Count",
        title="Top 15 Plots by Observation Count"
    )

    fig.update_traces(
        texttemplate="%{text:,}",
        textposition="outside"
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# TOP SITES
# ============================================================

if "Site_Name" in filtered_df.columns:

    st.markdown(
        '<div class="section-header">🏞 Site Analysis</div>',
        unsafe_allow_html=True
    )

    site_df = (
        filtered_df["Site_Name"]
        .value_counts()
        .head(15)
        .reset_index()
    )

    site_df.columns = [
        "Site_Name",
        "Observation_Count"
    ]

    fig = px.treemap(
        site_df,
        path=["Site_Name"],
        values="Observation_Count",
        title="Observation Distribution Across Top Sites"
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# DATA SUMMARY
# ============================================================

with st.expander("📋 View Filtered Data"):

    st.write(
        f"Showing **{len(filtered_df):,} observations**"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=450
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "🐦 Bird Habitat Analytics • Forest & Grassland Monitoring Dashboard"
)