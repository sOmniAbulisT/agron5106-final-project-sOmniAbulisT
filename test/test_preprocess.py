import os
import numpy as np
from src.preprocess import get_movie

def test_get_movie():
    csv_path = "data/raw/tmdb_5000_movies.csv"
    
    assert os.path.exists(csv_path), f"Raw data file missing at {csv_path}"
    
    titles, runtimes, ratings = get_movie(csv_path)
    
    assert isinstance(titles, np.ndarray), "titles should be a numpy array"
    assert isinstance(runtimes, np.ndarray), "runtimes should be a numpy array"
    assert isinstance(ratings, np.ndarray), "ratings should be a numpy array"
    
    assert len(titles) == len(runtimes) == len(ratings), "Arrays must have the same length"
    assert len(titles) > 0, "The processed movie list should not be empty"
    
    assert np.all(runtimes > 0), "All runtimes must be greater than 0"
    assert np.all(ratings > 0), "All ratings must be greater than 0"
    assert not np.isnan(runtimes).any(), "Runtimes contains NaN values"
    assert not np.isnan(ratings).any(), "Ratings contains NaN values"