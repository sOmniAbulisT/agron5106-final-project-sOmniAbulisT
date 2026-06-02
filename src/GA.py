import os
import random
import numpy as np
from src.objective import evaluation


# Selection 
def Selection(population, fitness_scores, k=3):
    pop_size = len(population)

    competitor_indices = random.sample(range(pop_size), k)

    winner_idx = competitor_indices[
        np.argmin(fitness_scores[competitor_indices])
    ]

    return population[winner_idx].copy()


# Crossover 
def Crossover(parent1, parent2, crossover_rate=0.8):
    if random.random() < crossover_rate:
        gene_length = len(parent1)
        mask = np.random.rand(gene_length) < 0.5

        child1 = np.where(mask, parent1, parent2)
        child2 = np.where(mask, parent2, parent1)

        return child1, child2
    else:
        return parent1.copy(), parent2.copy()


# Mutation
def Mutation(child, mutation_rate = 0.01): 
    gene_length = len(child)

    mutation_mask = np.random.rand(gene_length) < mutation_rate
    child[mutation_mask] = 1 - child[mutation_mask]

    return child


def GA(fitness_function, runtimes, ratings, max_time=900, pop_size=50, max_gen=200):

    DIM = len(runtimes)
    CONVERGENCE_TOL = 1e-4
    
    # 【核心優化 1】高維度最佳突變率設定 (1 / DIM)，避免優化軌跡被突變洗掉
    mutation_rate = 1.0 / DIM  

    # 【核心優化 2】嚴格合法的初始化策略
    # 初始化一個全 0 矩陣，每個人只隨機填入 2~4 部電影，保證初代總片長絕對不超時
    population = np.zeros((pop_size, DIM))
    for i in range(pop_size):
        num_initial_movies = random.randint(2, 4)
        initial_indices = random.sample(range(DIM), num_initial_movies)
        population[i, initial_indices] = 1

    # 演化主迴圈
    for gen in range(max_gen):
        fitness_scores = np.array([
            fitness_function(ind, runtimes, ratings, max_time) for ind in population
        ])

        # 收斂與早期停止條件
        sf = np.std(fitness_scores)
        if sf <= CONVERGENCE_TOL and np.min(fitness_scores) < 999999.0:
            break

        new_population = []
        while len(new_population) < pop_size:
            p1 = Selection(population, fitness_scores)
            p2 = Selection(population, fitness_scores)
            
            c1, c2 = Crossover(p1, p2)
            
            c1 = Mutation(c1, mutation_rate)
            c2 = Mutation(c2, mutation_rate)
            
            new_population.extend([c1, c2])

        population = np.array(new_population[:pop_size])

    # 找出最終最佳解
    final_fitness = np.array([
        fitness_function(ind, runtimes, ratings, max_time) for ind in population
    ])
    best_idx = np.argmin(final_fitness)

    return population[best_idx], final_fitness[best_idx]