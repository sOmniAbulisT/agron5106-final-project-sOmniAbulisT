import os
import numpy as np

from src.GA import GA
from src.objective import evaluation

if __name__ == "__main__":
    
    data_dir = "data/processed"
    runtimes = np.load(os.path.join(data_dir, "runtimes.npy"))
    ratings = np.load(os.path.join(data_dir, "ratings.npy"))
    titles = np.load(os.path.join(data_dir, "titles.npy"), allow_pickle=True)

    #
    best_chromosome, best_cost = GA(
        fitness_function=evaluation,
        runtimes=runtimes,
        ratings=ratings,
        max_time=900, 
        pop_size=50,
        max_gen=200
    )

    #
    selected_indices = np.where(best_chromosome == 1)[0]
    
    print("\n" + "=" * 20 + " GA RECOMMENDATION RESULTS " + "=" * 20)
    print(f"Optimal Chromosome Matrix: {best_chromosome}")
    print(f"Total Movies Selected: {len(selected_indices)} movies")
    print(f"Total Watch Time     : {np.sum(runtimes[selected_indices]):.1f} mins (Limit: 900 mins)")
    print(f"Total Optimized Value: {-best_cost:.2f} (Summed Rating)")
    print("-" * 67)
    print("Top Selected Movies for Your Weekend Marathon:")
    for i, idx in enumerate(selected_indices, 1):
        print(f"  {i}. {titles[idx]} ({runtimes[idx]} mins) | Rating: {ratings[idx]}")
    print("=" * 67)