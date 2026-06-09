import os
import random
import numpy as np

from src.SA import SA
from src.GA import GA

from src.objective import evaluation

# ==========================
RUN_SA = True
RUN_GA = True
# ==========================

def neighbor(state):
    next_state = state.copy()
    idx = random.randint(0, len(state) - 1)
    next_state[idx] = 1 - next_state[idx]
    return next_state

if __name__ == "__main__":

    data_dir = "data/processed"
    runtimes = np.load(os.path.join(data_dir, "runtimes.npy"))
    ratings = np.load(os.path.join(data_dir, "ratings.npy"))
    titles = np.load(os.path.join(data_dir, "titles.npy"), allow_pickle=True)
    
    num_movies = len(runtimes)

    # --------------------------------------------------
    # Genetic Algorithm
    # --------------------------------------------------
    if RUN_GA:
        print("\n" + "="*25 + " 1. START GENETIC ALGORITHM " + "="*25)
        best_chrom_ga, best_cost_ga = GA(
            fitness_function=evaluation,
            runtimes=runtimes,
            ratings=ratings,
            max_time=900,
            pop_size=50,
            max_gen=200
        )
        selected_ga = np.where(best_chrom_ga == 1)[0]
        
        print(f"\n[GA Results] Total Movies Selected: {len(selected_ga)}")
        print(f"Total Watch Time: {np.sum(runtimes[selected_ga]):.1f} mins (Limit: 900 mins)")
        print(f"Total Optimized Value: {-best_cost_ga:.2f} (Summed Rating)")
        print(f"All {len(selected_ga)} Selected Movies for Your Weekend Marathon:")
        for i, idx in enumerate(selected_ga, 1):
            print(f"  {i}. {titles[idx]} ({runtimes[idx]} mins) | Rating: {ratings[idx]}")
        print("=" * 76)

    # --------------------------------------------------
    # Simulated Annealing
    # --------------------------------------------------
    if RUN_SA:
        print("\n" + "="*25 + " 2. START SIMULATED ANNEALING " + "="*25)
        
        # 
        def sa_objective(state):
            return evaluation(state, runtimes, ratings, max_runtime=900)
        
        # 
        init_state = np.zeros(num_movies)
        init_state[random.sample(range(num_movies), 3)] = 1
        
        # 
        best_chrom_sa, best_cost_sa, history = SA(
            initial=init_state,
            objective=sa_objective,
            neighbor=neighbor,
            ini_temp=100.0,
            alpha=0.98,
            stop_temp=0.01,
            nIter=100
        )
        selected_sa = np.where(best_chrom_sa == 1)[0]
        
        print(f"\n[SA Results] Total Movies Selected: {len(selected_sa)}")
        print(f"Total Watch Time: {np.sum(runtimes[selected_sa]):.1f} mins (Limit: 900 mins)")
        print(f"Total Optimized Value: {-best_cost_sa:.2f} (Summed Rating)")
        print(f"All {len(selected_sa)} Selected Movies for Your Weekend Marathon:")
        for i, idx in enumerate(selected_sa, 1):
            print(f"  {i}. {titles[idx]} ({runtimes[idx]} mins) | Rating: {ratings[idx]}")
        print("=" * 78)