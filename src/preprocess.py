import pandas as pd
import numpy as np

def get_movie(csv_path = "data/raw/tmdb_5000_movies.csv"):
    df = pd.read_csv(csv_path)

    df_filter = df[["title", "runtime", "vote_average", "vote_count"]]
    df_clean = df_filter.dropna()

    condition = (df_clean["runtime"] > 0) & (df_clean["vote_average"] > 0) & (df_clean['vote_count'] >= 500)
    df_clean = df_clean[condition].reset_index(drop = True)

    titles = df_clean['title'].to_numpy()
    runtimes = df_clean['runtime'].to_numpy()
    ratings = df_clean['vote_average'].to_numpy()

    return titles, runtimes, ratings

if __name__ == "__main__":
    import os
    
    titles, runtimes, ratings = get_movie()
    
    os.makedirs("data/processed", exist_ok=True)
    
    np.save("data/processed/titles.npy", titles)
    np.save("data/processed/runtimes.npy", runtimes)
    np.save("data/processed/ratings.npy", ratings)
    
    print(f"Data preprocessing completed successfully!")
    print(f"Saved processed arrays to 'data/processed/'")