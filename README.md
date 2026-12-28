# Movie ETL + EDA Project

***Programming for AI (PAI) – Group Project***
                                                           
## Introduction
This project collects movie data from the OMDb API using Python. We validate and clean the data, save it in CSV and SQLite formats, and analyze movie ratings and genres. We also created a simple Streamlit web app to display the results.

## Project Steps

1. **Extract:** Get movie details from the OMDb API.
2. **Transform:** Validate data using Pydantic and clean it with pandas.
3. **Load:** Save data into CSV and SQLite database.
4. **EDA:** Analyze ratings and genres and create graphs using Matplotlib.
5. **Web App:** Display movie data and graphs using Streamlit.

## Group Members

| Member | Files | Task |
|---|---|---|
| 1 | extract.py | API data collection |
| 2 | transform.py | Data validation and cleaning |
| 3 | load.py, main.py | Saving data and running pipeline |
| 4 | eda.py, app.py | Data analysis and web app |


## Requirements

- Python 3.10 or newer
- OMDb API key        

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

Create a .env file using .env.example as a template and enter your OMDb API key before running main.py.

## Output Files

The program creates an `output` folder containing:

- `movies.csv` – Cleaned movie data
- `movies.db` – SQLite database
- `top_rated_movies.png` – Top-rated movies
- `genre_popularity.png` – Popular movie genres
- `average_genre_rating.png` – Average genre ratings
- `analysis_summary.txt` – Analysis results

## Run the Web App

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## GitHub and Deployment

1. Upload the project files and generated `output` folder to a public GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository.
4. Select `main` as the branch and `app.py` as the main file.
5. Deploy the app and copy your website URL.

**Note:** Do not upload your OMDb API key to GitHub. Add it through Streamlit Secrets if needed.

## Libraries Used

- Requests
- Pydantic
- Pandas
- Matplotlib
- SQLite3
- Streamlit
