
import streamlit as st
import pandas as pd
import joblib
import os

# ==========================================
# 1. PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROFESSIONAL NETFLIX THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #141414;
    color: white;
}

[data-testid="stHeader"] {
    background-color: #141414;
}

[data-testid="stAppViewContainer"] {
    background-color: #141414;
}

[data-testid="stSidebar"] {
    background-color: #202020;
}

/* Sidebar headings and labels */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #FFFFFF !important;
}

/* Dropdown text */
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #222222 !important;
}

/* Dropdown background */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
}

/* Search input text */
[data-testid="stSidebar"] input {
    color: #222222 !important;
    background-color: #FFFFFF !important;
}

/* Dropdown options */
[role="listbox"] *,
[role="option"] {
    color: #222222 !important;
    background-color: #FFFFFF !important;
}

/* Sidebar radio labels */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #E50914 !important;
}

div[data-testid="stMetric"] {
    background-color: #242424;
    border: 1px solid #444;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetricValue"] {
    color: white;
}

div[data-testid="stMetricLabel"] {
    color: #cccccc;
}

.stButton button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
}

hr {
    border-color: #444;
}

::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-track {
    background: #202020;
}

::-webkit-scrollbar-thumb {
    background: #E50914;
    border-radius: 10px;
}
/* Search Title Box Fix */
[data-testid="stSidebar"] [data-testid="stTextInput"] input {
    background-color: #FFFFFF !important;
    color: #222222 !important;
    -webkit-text-fill-color: #222222 !important;
    border: 1px solid #E50914 !important;
    border-radius: 8px !important;
}

/* Search Placeholder */
[data-testid="stSidebar"] [data-testid="stTextInput"] input::placeholder {
    color: #666666 !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD DATASET
# ==========================================


# ==========================================
# 3. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    try:
        data = pd.read_csv("data/netflix_cleaned_final.csv")

    except FileNotFoundError:
        data = pd.read_csv("data/netflix_cleaned.csv")

    data.columns = data.columns.str.strip()

    if "release_year" in data.columns:
        data["release_year"] = pd.to_numeric(
            data["release_year"],
            errors="coerce"
        )

    if "duration_value" in data.columns:
        data["duration_value"] = pd.to_numeric(
            data["duration_value"],
            errors="coerce"
        )

    return data


try:
    df = load_data()

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


@st.cache_resource
def load_ml_models():

    logistic_model = joblib.load(
        "models/logistic_regression_model.pkl"
    )

    random_forest_model = joblib.load(
        "models/random_forest_model.pkl"
    )

    return logistic_model, random_forest_model


try:
    logistic_model, random_forest_model = load_ml_models()

except Exception as e:
    st.error(f"ML Model loading error: {e}")
    st.stop()

# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    """
    <h1 style='text-align:center;'>
    🎬 NETFLIX ANALYTICS DASHBOARD
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align:center;color:#cccccc;'>
    Content Distribution | Trend Analysis | Business Intelligence
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown(
    """
    <h1 style='color:#E50914 !important;'>
    NETFLIX
    </h1>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "📌 SELECT DASHBOARD PAGE",
    [
        "Overview",
        "Content Analytics",
        "Trend Analysis",
        "Business Insights",
        "ML Prediction"
    ]
)

st.sidebar.markdown("---")

st.sidebar.subheader("🎛️ Dashboard Filters")


# ==========================================
# 6. FILTERS
# ==========================================


# ==========================================
# 6. FILTERS
# ==========================================

filtered_df = df.copy()

if "type" in df.columns:

    type_options = ["All"] + sorted(
        df["type"].dropna().astype(str).unique().tolist()
    )

    selected_type = st.sidebar.selectbox(
        "Content Type",
        type_options
    )

    if selected_type != "All":

        filtered_df = filtered_df[
            filtered_df["type"] == selected_type
        ]


if "release_year" in df.columns:

    year_options = sorted(
        df["release_year"].dropna().astype(int).unique().tolist()
    )

    selected_year = st.sidebar.selectbox(
        "Release Year",
        ["All"] + year_options
    )

    if selected_year != "All":

        filtered_df = filtered_df[
            filtered_df["release_year"] == selected_year
        ]


if "rating" in df.columns:

    rating_options = sorted(
        df["rating"].dropna().astype(str).unique().tolist()
    )

    selected_rating = st.sidebar.selectbox(
        "Rating",
        ["All"] + rating_options
    )

    if selected_rating != "All":

        filtered_df = filtered_df[
            filtered_df["rating"].astype(str) == selected_rating
        ]


if "title" in df.columns:

    search_title = st.sidebar.text_input(
        "Search Title",
        placeholder="Enter title..."
    )

    if search_title.strip():

        filtered_df = filtered_df[
            filtered_df["title"].astype(str).str.contains(
                search_title,
                case=False,
                na=False
            )
        ]


st.sidebar.markdown(
    f"""
    <div style="
        background-color: transparent;
        color: #FFFFFF;
        padding: 12px 5px;
        font-size: 16px;
        font-weight: bold;
        border-top: 1px solid #555555;
    ">
        📊 Showing Records: {len(filtered_df):,}
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 7. EMPTY DATA CHECK
# ==========================================

if filtered_df.empty:

    st.warning("No records found. Change your filters.")
    st.stop()


# ==========================================
# 8. HELPER FUNCTIONS
# ==========================================

def get_top_values(data, column, top_n=10):

    if column not in data.columns:
        return pd.Series(dtype="int64")

    values = (
        data[column]
        .dropna()
        .astype(str)
        .str.split(",")
        .explode()
        .str.strip()
    )

    values = values[values != ""]

    return values.value_counts().head(top_n)


def get_content_counts(data):

    if "type" not in data.columns:
        return pd.Series(dtype="int64")

    return data["type"].value_counts()


# ==========================================
# 9. COMMON KPI VALUES
# ==========================================

total_titles = len(filtered_df)

if "type" in filtered_df.columns:

    total_movies = (
        filtered_df["type"] == "Movie"
    ).sum()

    total_shows = (
        filtered_df["type"] == "TV Show"
    ).sum()

else:

    total_movies = 0
    total_shows = 0


if (
    "duration_value" in filtered_df.columns
    and "type" in filtered_df.columns
):

    avg_movie_duration = filtered_df.loc[
        filtered_df["type"] == "Movie",
        "duration_value"
    ].mean()

    avg_tv_seasons = filtered_df.loc[
        filtered_df["type"] == "TV Show",
        "duration_value"
    ].mean()

else:

    avg_movie_duration = float("nan")
    avg_tv_seasons = float("nan")


# ==========================================
# PAGE 1: OVERVIEW
# ==========================================

if page == "Overview":

    st.title("📊 Executive Overview")

    st.write(
        "Welcome to Netflix Content Distribution Dashboard."
    )

    st.subheader("Key Performance Indicators")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Titles",
        f"{total_titles:,}"
    )

    c2.metric(
        "Movies",
        f"{total_movies:,}"
    )

    c3.metric(
        "TV Shows",
        f"{total_shows:,}"
    )

    c4.metric(
        "Average Movie Duration",
        f"{avg_movie_duration:.1f} min"
        if pd.notna(avg_movie_duration)
        else "N/A"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("🍿 Movies vs TV Shows")

        content_counts = get_content_counts(filtered_df)

        if not content_counts.empty:

            st.bar_chart(
                content_counts,
                color="#E50914"
            )

    with right:

        st.subheader("🌍 Top Countries")

        country_data = get_top_values(
            filtered_df,
            "country",
            10
        )

        if not country_data.empty:

            st.bar_chart(
                country_data,
                color="#E50914"
            )

        else:

            st.info("Country data unavailable.")

    st.divider()

    st.subheader("📈 Release Year Trend")

    if "release_year" in filtered_df.columns:

        year_data = (
            filtered_df["release_year"]
            .dropna()
            .value_counts()
            .sort_index()
        )

        if not year_data.empty:

            st.line_chart(
                year_data,
                color="#E50914"
            )


# ==========================================
# PAGE 2: CONTENT ANALYTICS
# ==========================================

elif page == "Content Analytics":

    st.title("🎬 Content Analytics")

    st.write(
        "Detailed analysis of Netflix content."
    )

    left, right = st.columns(2)

    with left:

        st.subheader("🌍 Top Countries")

        country_data = get_top_values(
            filtered_df,
            "country",
            10
        )

        if not country_data.empty:

            st.bar_chart(
                country_data,
                color="#E50914"
            )

        else:

            st.info("Country data unavailable.")

    with right:

        st.subheader("🎭 Top Genres")

        genre_data = get_top_values(
            filtered_df,
            "listed_in",
            10
        )

        if not genre_data.empty:

            st.bar_chart(
                genre_data,
                color="#E50914"
            )

        else:

            st.info("Genre data unavailable.")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("🔞 Content Ratings")

        if "rating" in filtered_df.columns:

            rating_data = (
                filtered_df["rating"]
                .fillna("Not Rated")
                .value_counts()
            )

            st.bar_chart(
                rating_data,
                color="#E50914"
            )

    with right:

        st.subheader("⏱️ Movie Duration")

        if "duration_value" in filtered_df.columns:

            movie_data = filtered_df.loc[
                filtered_df["type"] == "Movie",
                "duration_value"
            ].dropna()

            if not movie_data.empty:

                st.bar_chart(
                    movie_data.value_counts().sort_index(),
                    color="#E50914"
                )

            else:

                st.info("Movie duration unavailable.")

    st.divider()

    st.subheader("📺 TV Show Seasons")

    if "duration_value" in filtered_df.columns:

        tv_data = filtered_df.loc[
            filtered_df["type"] == "TV Show",
            "duration_value"
        ].dropna()

        if not tv_data.empty:

            st.bar_chart(
                tv_data.value_counts().sort_index(),
                color="#E50914"
            )

    st.divider()

    st.subheader("📋 Content Explorer")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download Filtered Dataset",
        data=csv_data,
        file_name="netflix_filtered_data.csv",
        mime="text/csv"
    )


# ==========================================
# PAGE 3: TREND ANALYSIS
# ==========================================

elif page == "Trend Analysis":

    st.title("📈 Trend Analysis")

    st.write(
        "Explore Netflix content release patterns."
    )

    st.subheader("📅 Yearly Content Trend")

    if "release_year" in filtered_df.columns:

        year_data = (
            filtered_df["release_year"]
            .dropna()
            .value_counts()
            .sort_index()
        )

        if not year_data.empty:

            st.line_chart(
                year_data,
                color="#E50914"
            )

            peak_year = year_data.idxmax()

            st.success(
                f"Highest release year: {int(peak_year)} "
                f"with {int(year_data.max())} titles."
            )

    st.divider()
    
    st.subheader("🎬 Movie vs TV Show Trend")

    if (
        "release_year" in filtered_df.columns
        and "type" in filtered_df.columns
    ):

        type_year = (
            filtered_df.dropna(
                subset=["release_year", "type"]
            )
            .groupby(["release_year", "type"])
            .size()
            .unstack(fill_value=0)
        )

        if not type_year.empty:
            st.line_chart(type_year)

        else:
            st.info("Movie and TV Show trend data unavailable.")

    else:
        st.info("Required columns are unavailable.")


    

    st.divider()

    st.subheader("📆 Monthly Content Addition")

    if "month_added" in filtered_df.columns:

        month_data = (
            filtered_df["month_added"]
            .dropna()
            .astype(str)
            .value_counts()
        )

        if not month_data.empty:

            st.bar_chart(
                month_data,
                color="#E50914"
            )

        else:

            st.info("Monthly data unavailable.")

    else:

        st.info("month_added column is unavailable.")


# ==========================================
# PAGE 4: BUSINESS INSIGHTS
# ==========================================

elif page == "Business Insights":

    st.title("💡 Business Insights")

    st.write(
        "Netflix content performance and business findings."
    )

    st.subheader("📊 Content Distribution")

    movie_percentage = (
        total_movies / total_titles * 100
        if total_titles > 0 else 0
    )

    show_percentage = (
        total_shows / total_titles * 100
        if total_titles > 0 else 0
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Movie Share",
        f"{movie_percentage:.2f}%"
    )

    c2.metric(
        "TV Show Share",
        f"{show_percentage:.2f}%"
    )

    c3.metric(
        "Total Titles",
        f"{total_titles:,}"
    )

    st.divider()

    st.subheader("🌍 Country Insights")

    country_data = get_top_values(
        filtered_df,
        "country",
        5
    )

    if not country_data.empty:

        st.success(
            f"Top Country: {country_data.index[0]}"
        )

        st.bar_chart(
            country_data,
            color="#E50914"
        )

    st.divider()

    st.subheader("🎭 Genre Insights")

    genre_data = get_top_values(
        filtered_df,
        "listed_in",
        5
    )

    if not genre_data.empty:

        st.success(
            f"Top Genre: {genre_data.index[0]}"
        )

        st.bar_chart(
            genre_data,
            color="#E50914"
        )

    st.divider()

    st.subheader("⏱️ Duration Insights")

    c1, c2 = st.columns(2)

    c1.metric(
        "Average Movie Duration",
        f"{avg_movie_duration:.2f} minutes"
        if pd.notna(avg_movie_duration)
        else "N/A"
    )

    c2.metric(
        "Average TV Seasons",
        f"{avg_tv_seasons:.2f}"
        if pd.notna(avg_tv_seasons)
        else "N/A"
    )

    st.divider()

    st.subheader("🚀 Business Recommendations")

    st.markdown("""
    **1. Content Strategy**

    Monitor the balance between Movies and TV Shows.

    **2. Regional Strategy**

    Study leading content-producing countries
    to identify regional opportunities.

    **3. Genre Strategy**

    Use popular genres to guide future content planning.

    **4. Release Strategy**

    Study yearly and monthly release patterns.

    **5. Audience Strategy**

    Review content ratings to understand audience segments.
    """)

    st.divider()

    st.subheader("📌 Business Summary")

    st.write(
        f"Current filtered dataset contains {total_titles:,} titles, "
        f"including {total_movies:,} Movies and "
        f"{total_shows:,} TV Shows."
    )
# ==========================================
# ML PREDICTION PAGE
# ==========================================

elif page == "ML Prediction":

    st.title("🤖 Netflix ML Prediction")

    st.write(
        "Predict whether Netflix content is a Movie or TV Show."
    )

    st.divider()

    st.subheader("🎬 Enter Content Details")

    col1, col2 = st.columns(2)

    with col1:

        release_year = st.number_input(
            "Release Year",
            min_value=1900,
            max_value=2030,
            value=2020
        )

        duration_value = st.number_input(
            "Duration Value",
            min_value=1,
            max_value=1000,
            value=100
        )

    with col2:

        rating = st.selectbox(
            "Rating",
            [
                "TV-MA",
                "TV-14",
                "TV-PG",
                "R",
                "PG-13",
                "PG",
                "TV-Y",
                "TV-Y7"
            ]
        )

        listed_in = st.text_input(
            "Genre",
            value="Dramas, International Movies"
        )

    st.divider()

    if st.button("🔮 Predict Content Type"):

        input_data = pd.DataFrame({
            "release_year": [release_year],
            "duration_value": [duration_value],
            "rating": [rating],
            "listed_in": [listed_in]
        })

        st.subheader("📊 Prediction Results")
        # RANDOM FOREST AND LOGISTIC REGRESSION
        try:

            # RANDOM FOREST
            rf_prediction = random_forest_model.predict(input_data)[0]

            rf_probabilities = random_forest_model.predict_proba(input_data)[0]

            rf_confidence = max(rf_probabilities) * 100

            st.success("Random Forest Prediction")

            st.metric(
                "Predicted Content Type",
                str(rf_prediction)
            )

            st.metric(
                "Random Forest Confidence",
                f"{rf_confidence:.2f}%"
            )

            # LOGISTIC REGRESSION
            logistic_prediction = logistic_model.predict(input_data)[0]

            logistic_probabilities = logistic_model.predict_proba(input_data)[0]

            logistic_confidence = max(logistic_probabilities) * 100

            st.success("Logistic Regression Prediction")

            st.metric(
                "Predicted Content Type",
                str(logistic_prediction)
            )

            st.metric(
                "Logistic Regression Confidence",
                f"{logistic_confidence:.2f}%"
            )

            # DOWNLOAD PREDICTION REPORT
            report = pd.DataFrame({
                "Metric": [
                    "Release Year",
                    "Duration",
                    "Rating",
                    "Genre",
                    "Random Forest Prediction",
                    "Random Forest Confidence",
                    "Logistic Regression Prediction",
                    "Logistic Regression Confidence"
                ],
                "Value": [
                    release_year,
                    duration_value,
                    rating,
                    listed_in,
                    str(rf_prediction),
                    f"{rf_confidence:.2f}%",
                    str(logistic_prediction),
                    f"{logistic_confidence:.2f}%"
                ]
            })

            csv = report.to_csv(index=False)

            st.download_button(
                label="📥 Download Prediction Report",
                data=csv,
                file_name="netflix_prediction_report.csv",
                mime="text/csv"
            )

        except Exception as e:

            st.error(f"Prediction Error: {e}")
        # MODEL PERFORMANCE COMPARISON
        st.divider()

        st.subheader("📊 Model Performance Comparison")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Logistic Regression Accuracy",
                "99.72%"
            )

        with col2:
            st.metric(
                "Random Forest Accuracy",
                "99.89%"
            )

        st.success(
            "🏆 Best Performing Model: Random Forest"
        )

       # FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <p style='text-align:center;color:#aaaaaa;'>
    Netflix Analytics Dashboard |
    Data Science Project
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>

/* KPI Card Labels */
[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

/* KPI Card Values */
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

/* KPI Card Background */
[data-testid="stMetric"] {
    background-color: #252B3B !important;
    padding: 20px !important;
    border-radius: 12px !important;
    border: 1px solid #444B5A !important;
}

</style>
""", unsafe_allow_html=True)
