"""Run the complete ETL + EDA project."""

import os

from dotenv import load_dotenv
from extract import extract_movies
from transform import clean_movies
from load import save_movies
from eda import analyze_movies


def main():
    load_dotenv()
    print("Movie ETL + EDA Project")
    api_key = os.getenv("OMDB_API_KEY") or input("Enter your OMDb API key: ").strip()
    if not api_key:
        print("Get a free key from https://www.omdbapi.com/apikey.aspx")
        return

    try:
        print("\n1. Extracting movie data...")
        raw_movies = extract_movies(api_key)

        print("\n2. Validating and cleaning...")
        movies = clean_movies(raw_movies)

        print("\n3. Saving the data...")
        save_movies(movies)

        print("\n4. Analyzing the data...")
        analyze_movies(movies)

        print("\nDone! See the output folder for your files and charts.")
    except (RuntimeError, ValueError) as error:
        print("Project stopped:", error)


if __name__ == "__main__":
    main()
