"""Get movie information from the OMDb API."""

import time
import requests

API_URL = "https://www.omdbapi.com/"
SEARCH_WORDS = ["love", "star", "night", "world", "life", "time"]

def get_movie_data(api_key, parameters):
    """Send one request and return its JSON data."""
    try:
        response = requests.get(
            API_URL,
            params={"apikey": api_key, **parameters},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except requests.Timeout:
        raise RuntimeError("OMDb took too long to respond. Try again.")
    except requests.RequestException:
        raise RuntimeError("Could not reach OMDb. Check your internet connection or API limit.")
    except ValueError:
        raise RuntimeError("OMDb did not return valid JSON.")

    if not isinstance(data, dict):
        raise RuntimeError("Unexpected response from OMDb.")

    if data.get("Response") == "False":
        message = data.get("Error", "Unknown error")
        if "not found" in message.lower():
            return None
        raise RuntimeError("OMDb error: " + message)

    return data


def extract_movies(api_key, search_words=None, limit=40):
    """Search for movie IDs, then fetch full details for each movie."""
    if search_words is None:
        search_words = SEARCH_WORDS

    movies = []
    seen_ids = set()

    for word in search_words:
        word = word.strip()
        if not word:
            continue

        # OMDb returns up to 10 search results on each page.
        for page in (1, 2):
            search = get_movie_data(
                api_key, {"s": word, "type": "movie", "page": page}
            )
            if search is None:
                break

            for result in search.get("Search", []):
                movie_id = result.get("imdbID")
                if not movie_id or movie_id in seen_ids:
                    continue
                seen_ids.add(movie_id)

                details = get_movie_data(api_key, {"i": movie_id})
                if details and details.get("Type") == "movie":
                    movies.append(details)
                    print(f"Found {len(movies)}: {details.get('Title')}")

                if len(movies) >= limit:
                    return movies
                time.sleep(0.1)

            total = int(search.get("totalResults", 0))
            if page * 10 >= total:
                break

    if not movies:
        raise RuntimeError("No movies found. Try different search words.")

    print(f"Collected {len(movies)} movies.")
    return movies
