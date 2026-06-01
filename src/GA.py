import numpy as np
import random

# Evaluation
def Fitness(population, weight, values, weight_limit, penalty):
    total_values = population.dot(values)
    total_weights = population.dot(weight)

    excess_weights = np.maximum(0, total_weights-weight_limit)

    fitness_scores = total_values - (penalty * excess_weights)

    return fitness_scores

# Selection
def Selection(population, fitness_score, k = 3):
    pop_size = len(population)
    
    competitor_indices = random.sample(range(pop_size), k)
    winner_idx = competitor_indices[np.argmax(fitness_score[competitor_indices])]

    return population[winner_idx].copy()

# Crossover
def Crossover(parent1, parent2, crossover_rate = 0.8):
    if random.random() < crossover_rate:
        gene_length = len(parent1)

        mask = np.random.rand(gene_length) < 0.5

        child1 = np.where(mask, parent1, parent2)
        child2 = np.where(mask, parent2, parent1)

        return child1, child2
    else:
        return parent1.copy(), parent2.copy()
    
# Mutation
def Mutation(child, mutation_rate = 0.05):
    gene_length = len(child)

    mutation_mask = np.random.rand(gene_length) < mutation_rate
    child[mutation_mask] = 1 - child[mutation_mask]

    return child

def GA():

    # --- 
    movie_lengths = np.array([148, 169, 152, 130, 106, 140, 180, 113, 150, 69]) 
    movie_ratings = np.array([8.8, 8.7, 9.0, 8.5, 7.8, 8.2, 8.4, 8.4, 7.3, 7.5]) 
    
    DIM = len(movie_lengths)
    POP_SIZE = 50           
    MAX_GEN = 200           
    MAX_TIME = 360         
    PENALTY_RATE = 0.5      
    CONVERGENCE_TOL = 1e-4  

    # --- Initilization ---
    population = np.random.randint(2, size=(POP_SIZE, DIM))
    
    # --- Evolution ---
    for gen in range(MAX_GEN):
        fitness_scores = Fitness(population, movie_lengths, movie_ratings, MAX_TIME, PENALTY_RATE)
        
        sf = np.std(fitness_scores)
        if sf <= CONVERGENCE_TOL:
            print(f"\n[Info] Convergence reached at generation {gen} (Std: {sf:.5f}). Triggering early stopping!")
            break
            
        new_population = []
        
        # reproduction
        while len(new_population) < POP_SIZE:
            # selection
            p1 = Selection(population, fitness_scores)
            p2 = Selection(population, fitness_scores)
            
            # crossover
            c1, c2 = Crossover(p1, p2)
            
            # mutation
            c1 = Mutation(c1)
            c2 = Mutation(c2)
            
            new_population.extend([c1, c2])
            
        # Alternation of Generations
        population = np.array(new_population[:POP_SIZE])

    # --- Results ---
    final_fitness = Fitness(population, movie_lengths, movie_ratings, MAX_TIME, PENALTY_RATE)
    best_idx = np.argmax(final_fitness)
    best_chromosome = population[best_idx]
    
    print("\n=== GA Optimization Results ===")
    print(f"Best Chromosome: {best_chromosome}")
    print(f"Total IMDb Score: {best_chromosome.dot(movie_ratings):.1f}")
    print(f"Total Watch Time: {best_chromosome.dot(movie_lengths)} mins (Limit: {MAX_TIME} mins)")

# 執行主程式
if __name__ == "__main__":
    GA()