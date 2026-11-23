"""Analyze the cleaned movies and make charts using Matplotlib."""

import matplotlib
matplotlib.use("Agg")  # Save charts as image files.
import matplotlib.pyplot as plt

from load import OUTPUT


def analyze_movies(df):
    OUTPUT.mkdir(exist_ok=True)

    # Ratings can be missing, so exclude them from rating calculations.
    rated = df.dropna(subset=["imdb_rating"])
    top_movies = rated.nlargest(10, "imdb_rating")

    # A movie can have more than one genre, e.g. "Action, Adventure".
    genres = df.copy()
    genres["genre"] = genres["genre"].str.split(",")
    genres = genres.explode("genre")
    genres["genre"] = genres["genre"].str.strip()
    genres = genres[genres["genre"] != "Unknown"]

    popular_genres = genres["genre"].value_counts().head(10)
    average_ratings = (
        genres.groupby("genre")["imdb_rating"]
        .mean().dropna().sort_values(ascending=False).head(10)
    )

    chart_files = [
        "top_rated_movies.png",
        "genre_popularity.png",
        "average_genre_rating.png",
    ]
    for name in chart_files:
        (OUTPUT / name).unlink(missing_ok=True)

    if not top_movies.empty:
        labels = top_movies["title"] + " (" + top_movies["year"].astype(str) + ")"
        plt.figure(figsize=(9, 5))
        plt.barh(labels.iloc[::-1], top_movies["imdb_rating"].iloc[::-1])
        plt.xlabel("IMDb rating")
        plt.xlim(0, 10)
        plt.title("Top Rated Movies in Our Dataset")
        plt.tight_layout()
        plt.savefig(OUTPUT / chart_files[0])
        plt.close()

    if not popular_genres.empty:
        plt.figure(figsize=(9, 5))
        popular_genres.iloc[::-1].plot(kind="barh")
        plt.xlabel("Number of movies")
        plt.title("Most Common Genres in Our Dataset")
        plt.tight_layout()
        plt.savefig(OUTPUT / chart_files[1])
        plt.close()

    if not average_ratings.empty:
        plt.figure(figsize=(9, 5))
        average_ratings.iloc[::-1].plot(kind="barh")
        plt.xlabel("Average IMDb rating")
        plt.xlim(0, 10)
        plt.title("Average Rating by Genre in Our Dataset")
        plt.tight_layout()
        plt.savefig(OUTPUT / chart_files[2])
        plt.close()

    lines = [
        "MOVIE ETL + EDA RESULTS",
        f"Total movies: {len(df)}",
        f"Movies with IMDb ratings: {len(rated)}",
        "",
        "TOP RATED MOVIES",
    ]
    for movie in top_movies.itertuples():
        lines.append(f"{movie.title} ({movie.year}): {movie.imdb_rating}/10")

    lines.append("\nMOST COMMON GENRES")
    for genre, count in popular_genres.items():
        lines.append(f"{genre}: {count}")

    lines.append("\nAVERAGE RATING BY GENRE")
    for genre, rating in average_ratings.items():
        lines.append(f"{genre}: {rating:.2f}/10")

    lines.append("\nThese results only describe the movies we collected.")
    (OUTPUT / "analysis_summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("Saved analysis charts and summary.")
