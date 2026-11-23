"""Save the cleaned movies in CSV and SQLite formats."""

import sqlite3
from pathlib import Path

OUTPUT = Path(__file__).parent / "output"


def save_movies(df):
    OUTPUT.mkdir(exist_ok=True)
    df.to_csv(OUTPUT / "movies.csv", index=False)

    with sqlite3.connect(OUTPUT / "movies.db") as connection:
        df.to_sql("movies", connection, if_exists="replace", index=False)
        count = connection.execute("SELECT COUNT(*) FROM movies").fetchone()[0]

    print(f"Saved {count} movies to CSV and SQLite.")
