""" Simple website to view and run our movie ETL + EDA project. """

import os
import pandas as pd
import streamlit as st

from extract import extract_movies, SEARCH_WORDS
from transform import clean_movies
from load import save_movies, OUTPUT
from eda import analyze_movies
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Movie ETL + EDA", page_icon="🎬")
st.title("🎬 Movie ETL + EDA")
st.write("We collected movie data from OMDb, cleaned it, and analyzed ratings and genres.")

# A saved CSV lets visitors view the website without an API key.
csv_file = OUTPUT / "movies.csv"
if "movies" in st.session_state:
    movies = st.session_state["movies"]
elif csv_file.exists():
    movies = pd.read_csv(csv_file)
else:
    movies = None

if movies is not None and not movies.empty:
    st.subheader("Movie dataset")
    col1, col2 = st.columns(2)
    col1.metric("Movies", len(movies))
    col2.metric("Movies with ratings", int(movies["imdb_rating"].notna().sum()))
    st.dataframe(movies, hide_index=True, use_container_width=True)
    st.download_button(
        "Download CSV",
        movies.to_csv(index=False),
        file_name="movies.csv",
        mime="text/csv",
    )

    charts = [
        ("Top rated movies", "top_rated_movies.png"),
        ("Most common genres", "genre_popularity.png"),
        ("Average rating by genre", "average_genre_rating.png"),
    ]
    if any(not (OUTPUT / filename).exists() for _, filename in charts):
        analyze_movies(movies)

    for title, filename in charts:
        if (OUTPUT / filename).exists():
            st.subheader(title)
            st.image(str(OUTPUT / filename))
        else:
            st.write(f"{title}: Not enough data to make this chart.")

    st.caption("The results represent our search-based movie sample, not every movie.")
else:
    st.info("No movie data yet. Use the form below to collect movies from OMDb.")

st.subheader("Collect new movie data")

# Read the key from deployment settings, or allow manual entry locally.
api_key = st.text_input("Enter your OMDb API key", type="password")

if not api_key:
    api_key = os.getenv("OMDB_API_KEY", "")

if not api_key:
    try:
        api_key = st.secrets.get("OMDB_API_KEY", "")
    except (FileNotFoundError, KeyError):
        api_key = ""
        
words = st.text_input("Search words", value=", ".join(SEARCH_WORDS))
limit = st.number_input("Number of movies", min_value=10, max_value=60, value=40, step=10)

if st.button("Fetch and analyze movies"):
    search_words = [word.strip() for word in words.split(",") if word.strip()]
    if not api_key:
        st.warning("Enter an OMDb API key first.")
    elif not search_words:
        st.warning("Enter at least one search word.")
    else:
        try:
            with st.spinner("Getting movie information from OMDb..."):
                raw_movies = extract_movies(api_key, search_words, int(limit))
                movies = clean_movies(raw_movies)
                save_movies(movies)
                analyze_movies(movies)
                st.session_state["movies"] = movies
            st.success(f"Collected and analyzed {len(movies)} movies.")
            st.rerun()
        except (RuntimeError, ValueError) as error:
            st.error(str(error))
