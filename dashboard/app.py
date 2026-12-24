
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Netflix Business Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. CUSTOM DASHBOARD THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #141414;
    color: white;
}

h1, h2, h3 {
    color: #E50914;
}

[data-testid="stMetric"] {
    background-color: #222222;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #333333;
}

[data-testid="stSidebar"] {
    background-color: #202020;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD DATASET
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "netflix_cleaned.csv"
)

@st.cache_data
def load_data():

    if not DATA_PATH.exists():
        st.error(f"Dataset not found: {DATA_PATH}")
        st.stop()

    data = pd.read_csv(DATA_PATH)

    # Standardize column names
    data.columns = data.columns.str.strip()

    # Convert release year to numeric
    if "release_year" in data.columns:
        data["release_year"] = pd.to_numeric(
            data["release_year"],
            errors="coerce"
        )

    return data


df = load_data()

# Check required columns
required_columns = [
    "type",
    "release_year",
    "country",
    "listed_in",
    "rating",
    "duration"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

# =====================================================
# 4. PREPARE DATA
# =====================================================

df["type"] = df["type"].astype("string")

# Extract movie duration
df["duration_minutes"] = pd.to_numeric(
    df["duration"].astype("string").str.extract(
        r"(\d+)"
    )[0],
    errors="coerce"
)

# Extract TV show seasons
df["seasons"] = pd.to_numeric(
    df["duration"].astype("string").str.extract(
        r"(\d+)"
    )[0],
    errors="coerce"
)

# Prepare genre lists
df["genre_list"] = (
    df["listed_in"]
    .fillna("")
    .apply(
        lambda x: [
            genre.strip()
            for genre in x.split(",")
            if genre.strip()
        ]
    )
)

# Prepare country lists
df["country_list"] = (
    df["country"]
    .fillna("")
    .apply(
        lambda x: [
            country.strip()
            for country in x.split(",")
            if country.strip()
        ]
    )
)

# =====================================================
# 5. DASHBOARD HEADER
# =====================================================

st.title("🎬 NETFLIX BUSINESS INTELLIGENCE DASHBOARD")

st.markdown(
    "### Explore Netflix Content, Catalogue Trends and Insights"
)

st.caption(
    "Interactive Data Analytics | Movies | TV Shows | Genres | Countries"
)

st.divider()

# =====================================================
# 6. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🎬 Dashboard Filters")

st.sidebar.markdown("Customize your analysis below.")

# Content type filter
content_types = sorted(
    df["type"].dropna().unique().tolist()
)

selected_type = st.sidebar.selectbox(
    "Content Type",
    ["All"] + content_types
)

# Release year filter
years = sorted(
    df["release_year"].dropna().unique().astype(int).tolist()
)

selected_year = st.sidebar.selectbox(
    "Release Year",
    ["All"] + years
)

# Country filter
all_countries = sorted({
    country
    for countries in df["country_list"]
    for country in countries
})

selected_country = st.sidebar.selectbox(
    "Country",
    ["All"] + all_countries
)

# Genre filter
all_genres = sorted({
    genre
    for genres in df["genre_list"]
    for genre in genres
})

selected_genres = st.sidebar.multiselect(
    "Genres",
    all_genres,
    default=[]
)

# =====================================================
# 7. APPLY FILTERS
# =====================================================

filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["release_year"] == selected_year
    ]

if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df["country_list"].apply(
            lambda countries: selected_country in countries
        )
    ]

if selected_genres:
    filtered_df = filtered_df[
        filtered_df["genre_list"].apply(
            lambda genres: any(
                genre in genres
                for genre in selected_genres
            )
        )
    ]

# =====================================================
# 8. KPI CARDS
# =====================================================

st.subheader("📊 Netflix Catalogue Overview")

total_titles = len(filtered_df)

total_movies = (
    filtered_df["type"] == "Movie"
).sum()

total_tv = (
    filtered_df["type"] == "TV Show"
).sum()

unique_years = filtered_df["release_year"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Titles",
    f"{total_titles:,}"
)

col2.metric(
    "Movies",
    f"{total_movies:,}"
)

col3.metric(
    "TV Shows",
    f"{total_tv:,}"
)

col4.metric(
    "Release Years",
    f"{unique_years:,}"
)

st.caption(
    f"Showing {total_titles:,} of {len(df):,} total records."
)

st.divider()

# =====================================================
# 9. CONTENT DISTRIBUTION
# =====================================================

st.subheader("🎥 Movies vs TV Shows Distribution")

if not filtered_df.empty:

    content_counts = filtered_df["type"].value_counts()

    fig1 = px.pie(
        names=content_counts.index,
        values=content_counts.values,
        hole=0.45,
        title="Movies vs TV Shows",
        color_discrete_sequence=["#E50914", "#F5F5F1"]
    )

    fig1.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

else:
    st.info("No content available for the selected filters.")

# =====================================================
# 10. TOP GENRES
# =====================================================

st.subheader("🎭 Top 10 Netflix Genres")

genre_data = (
    filtered_df["genre_list"]
    .explode()
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

genre_data.columns = [
    "Genre",
    "Total Titles"
]

if not genre_data.empty:

    fig2 = px.bar(
        genre_data,
        x="Total Titles",
        y="Genre",
        orientation="h",
        text="Total Titles",
        title="Most Common Netflix Genres",
        color="Total Titles",
        color_continuous_scale="Reds"
    )

    fig2.update_layout(
        template="plotly_dark",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# 11. CONTENT RATINGS
# =====================================================

st.subheader("🔞 Content Ratings Analysis")

rating_data = (
    filtered_df["rating"]
    .dropna()
    .value_counts()
    .reset_index()
)

rating_data.columns = [
    "Rating",
    "Total Titles"
]

if not rating_data.empty:

    fig3 = px.bar(
        rating_data,
        x="Rating",
        y="Total Titles",
        text="Total Titles",
        title="Netflix Content by Rating",
        color="Total Titles",
        color_continuous_scale="Reds"
    )

    fig3.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# =====================================================
# 12. RELEASE YEAR TRENDS
# =====================================================

st.subheader("📈 Netflix Content Release Trends")

release_data = (
    filtered_df
    .dropna(subset=["release_year"])
    .groupby(["release_year", "type"])
    .size()
    .reset_index(name="Total Titles")
)

if not release_data.empty:

    fig4 = px.line(
        release_data,
        x="release_year",
        y="Total Titles",
        color="type",
        markers=True,
        title="Movies and TV Shows by Release Year",
        color_discrete_sequence=["#E50914", "#F5F5F1"]
    )

    fig4.update_layout(
        template="plotly_dark",
        xaxis_title="Release Year",
        yaxis_title="Number of Titles"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# =====================================================
# 13. MOVIE DURATION ANALYSIS
# =====================================================

st.subheader("🎞️ Movie Duration Analysis")

movie_data = filtered_df[
    filtered_df["type"] == "Movie"
].dropna(subset=["duration_minutes"])

if not movie_data.empty:

    average_duration = movie_data[
        "duration_minutes"
    ].mean()

    median_duration = movie_data[
        "duration_minutes"
    ].median()

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Movie Duration",
        f"{average_duration:.1f} minutes"
    )

    col2.metric(
        "Median Movie Duration",
        f"{median_duration:.1f} minutes"
    )

    fig5 = px.histogram(
        movie_data,
        x="duration_minutes",
        nbins=30,
        title="Distribution of Movie Durations",
        labels={
            "duration_minutes": "Duration (Minutes)"
        },
        color_discrete_sequence=["#E50914"]
    )

    fig5.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

else:
    st.info("No movie duration data available.")

# =====================================================
# 14. TV SHOW SEASONS ANALYSIS
# =====================================================

st.subheader("📺 TV Show Seasons Analysis")

tv_data = filtered_df[
    filtered_df["type"] == "TV Show"
].dropna(subset=["seasons"])

if not tv_data.empty:

    season_data = (
        tv_data["seasons"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    season_data.columns = [
        "Seasons",
        "Total Shows"
    ]

    fig6 = px.bar(
        season_data,
        x="Seasons",
        y="Total Shows",
        text="Total Shows",
        title="TV Shows by Number of Seasons",
        color="Total Shows",
        color_continuous_scale="Reds"
    )

    fig6.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

else:
    st.info("No TV Show season data available.")

# =====================================================
# 15. COUNTRY ANALYSIS
# =====================================================

st.subheader("🌍 Top 10 Content-Producing Countries")

country_data = (
    filtered_df["country_list"]
    .explode()
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

country_data.columns = [
    "Country",
    "Total Titles"
]

if not country_data.empty:

    fig7 = px.bar(
        country_data,
        x="Total Titles",
        y="Country",
        orientation="h",
        text="Total Titles",
        title="Netflix Content by Country",
        color="Total Titles",
        color_continuous_scale="Reds"
    )

    fig7.update_layout(
        template="plotly_dark",
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig7,
        use_container_width=True
    )

# =====================================================
# 16. DATA EXPLORER
# =====================================================

st.divider()

st.subheader("🔍 Netflix Dataset Explorer")

with st.expander("View Filtered Dataset"):

    st.write(
        f"Total Records: {len(filtered_df):,}"
    )

    st.dataframe(
        filtered_df.drop(
            columns=["genre_list", "country_list"],
            errors="ignore"
        ),
        use_container_width=True
    )

# Download filtered data
csv_data = filtered_df.drop(
    columns=["genre_list", "country_list"],
    errors="ignore"
).to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Netflix Dataset",
    data=csv_data,
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)

# =====================================================
# 17. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center; color:gray;">

<h4>Netflix Business Intelligence Dashboard</h4>

<p>Built using Python, Pandas, Plotly and Streamlit</p>

<p>Data Analytics | Exploratory Data Analysis | Business Intelligence</p>

</div>
""", unsafe_allow_html=True)

st.success(
    "Netflix Business Intelligence Dashboard Loaded Successfully!"
)
