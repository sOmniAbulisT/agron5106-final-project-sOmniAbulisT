import numpy as np
import pytest

from src.GA import Selection, Crossover, Mutation

def test_selection():
    population = np.array([[1, 0], [0, 1], [1, 1]])
    
    scores = np.array([10.0, 999999.0, 30.0])
    
    winner = Selection(population, scores, k=3)
    
    assert len(winner) == 2
    
    np.testing.assert_array_equal(winner, np.array([1, 0]))

def test_crossover():
    p1 = np.array([1, 1, 1, 1, 1])
    p2 = np.array([0, 0, 0, 0, 0])
    
    c1, c2 = Crossover(p1, p2, crossover_rate=1.0) # 強制 100% 交配率進行測試
    
    assert len(c1) == 5
    assert len(c2) == 5
    
    assert np.all(np.isin(c1, [0, 1]))
    assert np.all(np.isin(c2, [0, 1]))

def test_mutation():
    child = np.array([0, 0, 0, 0, 0])
    
    mutated_child = Mutation(child, mutation_rate=1.0) # 強制 100% 突變率進行測試
    
    assert len(mutated_child) == 5
    
    np.testing.assert_array_equal(mutated_child, np.array([1, 1, 1, 1, 1]))