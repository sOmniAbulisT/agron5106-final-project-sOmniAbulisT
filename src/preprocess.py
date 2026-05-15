import pandas as pd 
import re

def clean_duration(duration_str):
    if pd.isna(duration_str) or "min" not in duration_str:
        return None
    
    match = re.search(r'(\d+)', duration_str)
    return int(match.group(1)) if match else None

def main():
    input_path = "data/raw/netflix_titles.csv"
    output_path = "data/processed/netflix_cleaned.csv"

    df = pd.read_csv(input_path)

    movies = df[df["type"] == "Movie"].copy()
    movies['duration_min'] = movies['duration'].apply(clean_duration)

    movies = movies.dropna(subset=["duration_min"])
    movies.to_csv(output_path, index = False)

if __name__ == "__main__":
    main()