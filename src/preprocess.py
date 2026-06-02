import pandas as pd
import numpy as np

def get_movie(csv_path = "data/raw/tmdb_5000_movies.csv"):
    df = pd.read_csv(csv_path)

    df_filter = df[["title", "runtime", "vote_average", "vote_count"]]
    df_clean = df_filter.dropna()

    condition = (df_clean["runtime"] > 0) & (df_clean["vote_average"] > 0) & (df_clean['vote_count'] >= 500)
    df_clean = df_clean[condition].reset_index(drop = True)

    titles = df_clean["title"].values
    runtimes = df_clean["runtime"].values
    ratings = df_clean["vote_average"].values

    return titles, runtimes, ratings

if __name__ == "__main__":
    titles, runtimes, ratings = get_movie()
    print(f"Data preprocessing completed successfully!")
    print(f"Total mainstream movies retained: {len(titles)}")
    if len(titles) > 0:
        print(f"Example movie: {titles[0]} | Runtime: {runtimes[0]} mins | Rating: {ratings[0]}")