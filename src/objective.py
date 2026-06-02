import os
import numpy as np

def evaluation(solution, runtimes, ratings, max_runtime = 900):

    selected_indices = np.where(solution == 1)[0]

    if len(selected_indices) == 0:
        return 999999.0
    
    total_runtime = np.sum(runtimes[selected_indices])

    if total_runtime > max_runtime:
        return 999999.0
        
    total_rating = np.sum(ratings[selected_indices])
    
    return float(-total_rating)