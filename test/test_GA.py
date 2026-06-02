import numpy as np
import pytest

# Assuming your GA.py contains these functions: Fitness, Selection, Crossover, Mutation
from src.GA import Fitness, Selection, Crossover, Mutation

def test_fitness():
    # Prepare mock data: 3 movie lists, each containing 3 movies
    population = np.array([
        [1, 1, 0],  # Total length 120, total score 16
        [1, 1, 1],  # Total length 190, total score 23 (Overtime)
        [0, 0, 0]   # Total length 0, total score 0
    ])
    weights = np.array([60, 60, 70])  # Movie lengths (minutes)
    values = np.array([8, 8, 7])      # IMDb scores
    weight_limit = 150                # Maximum time limit
    penalty = 0.5                     # Overtime penalty weight
    
    # Execute the Fitness function
    scores = Fitness(population, weights, values, weight_limit, penalty)
    
    # Verify the results
    # First list: 16 - 0 = 16
    # Second list: 23 - (190 - 150) * 0.5 = 23 - 20 = 3
    # Third list: 0
    np.testing.assert_array_equal(scores, np.array([16.0, 3.0, 0.0]))

def test_selection():
    population = np.array([[1, 0], [0, 1], [1, 1]])
    scores = np.array([10, 20, 30])
    
    winner = Selection(population, scores, k=2)
    
    # Verify that the winner's length matches the gene length (2)
    assert len(winner) == 2
    
    # Verify that the winner's gene array is identical to one of the individuals in the original population
    assert any(np.array_equal(winner, ind) for ind in population)

def test_crossover():
    p1 = np.array([1, 1, 1, 1, 1])
    p2 = np.array([0, 0, 0, 0, 0])
    
    c1, c2 = Crossover(p1, p2, crossover_rate=1.0) # Force 100% crossover rate for testing
    
    # Verify shape/length
    assert len(c1) == 5
    assert len(c2) == 5
    
    # Verify boundary values (genes must be exclusively 0 or 1)
    assert np.all(np.isin(c1, [0, 1]))
    assert np.all(np.isin(c2, [0, 1]))

def test_mutation():
    child = np.array([0, 0, 0, 0, 0])
    
    mutated_child = Mutation(child, mutation_rate=1.0) # Force 100% mutation rate for testing
    
    # Verify shape/length
    assert len(mutated_child) == 5
    
    # Since the original array is all 0s, a 100% mutation rate should flip them all to 1s
    np.testing.assert_array_equal(mutated_child, np.array([1, 1, 1, 1, 1]))