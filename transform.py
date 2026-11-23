"""Check movie data using Pydantic and clean it using pandas."""

import pandas as pd
from pydantic import BaseModel, Field, ValidationError


class Movie(BaseModel):
    imdb_id: str = Field(pattern=r"^tt\d+$")
    title: str = Field(min_length=1)
    year: int = Field(ge=1888, le=2100)
    genre: str
    imdb_rating: float | None = Field(default=None, ge=0, le=10)


def clean_movies(raw_movies):
    rows = []
    invalid = 0

    for item in raw_movies:
        try:
            title = str(item.get("Title", "")).strip()
            if not title or title == "N/A":
                invalid += 1
                continue

            rating = item.get("imdbRating")
            if rating in ("N/A", "", None):
                rating = None

            genre = item.get("Genre")
            if genre in ("N/A", "", None):
                genre = "Unknown"

            movie = Movie(
                imdb_id=item.get("imdbID", ""),
                title=title,
                year=item.get("Year"),
                genre=genre,
                imdb_rating=rating,
            )
            rows.append(movie.model_dump())
        except (ValidationError, ValueError, TypeError):
            invalid += 1

    if not rows:
        raise ValueError("No valid movie records were found.")

    df = pd.DataFrame(rows)
    before = len(df)
    df = df.drop_duplicates(subset="imdb_id")
    df = df.sort_values("title").reset_index(drop=True)

    print("Valid movies:", len(df))
    print("Invalid records:", invalid)
    print("Duplicates removed:", before - len(df))
    print("Movies without ratings:", df["imdb_rating"].isna().sum())
    return df
