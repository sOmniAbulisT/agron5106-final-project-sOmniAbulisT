import sys
import os
import pytest
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), "../src"))

from SA import SA

def test_sa_find_minimum():

    def simple_objctive(state):
        return (state[0]-5.0)**2
    
    def simple_neighbor(state):
        new_state = state.copy()
        new_state[0] += np.random.uniform(-1.0, 1.0)
        return new_state
    
    initial_state = np.array([100.0])

    best_state, best_cost, history = SA(initial=initial_state, 
                                        objective=simple_objctive, 
                                        neighbor=simple_neighbor, 
                                        ini_temp=100.0, 
                                        alpha=0.90, 
                                        stop_temp=1e-3, 
                                        nIter=50)
    
    assert abs(best_state[0] - 5.0) < 1.0
    assert best_cost < 1.0