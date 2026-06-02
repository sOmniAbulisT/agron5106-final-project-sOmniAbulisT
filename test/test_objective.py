import os
import numpy as np

from src.objective import evaluation 

def test_evaluation():

    data_dir = "data/processed"
    runtimes_path = os.path.join(data_dir, "runtimes.npy")
    ratings_path = os.path.join(data_dir, "ratings.npy")
    
    assert os.path.exists(runtimes_path), "runtimes.npy is missing from data/processed/"
    assert os.path.exists(ratings_path), "ratings.npy is missing from data/processed/"
    
    runtimes = np.load(runtimes_path)
    ratings = np.load(ratings_path)
    num_movies = len(runtimes)
    
    sol_empty = np.zeros(num_movies)
    cost_empty = evaluation(sol_empty, runtimes, ratings)
    assert cost_empty == 999999.0, "Empty solution should be penalized with 999999.0"
    
    sol_all = np.ones(num_movies)
    cost_all = evaluation(sol_all, runtimes, ratings)
    assert cost_all == 999999.0, "Overtime solution should be penalized with 999999.0"
    
    sol_valid = np.zeros(num_movies)
    sol_valid[:5] = 1
    cost_valid = evaluation(sol_valid, runtimes, ratings)
    
    expected_rating = np.sum(ratings[:5])
    assert cost_valid == -float(expected_rating), f"Expected {-expected_rating}, but got {cost_valid}"
    assert cost_valid < 0, "Valid solution cost must be a negative value"