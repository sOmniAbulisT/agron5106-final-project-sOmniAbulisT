import math
import random

def SA(initial, objective, neighbor, ini_temp, alpha, stop_temp, nIter):
    current_state = initial
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = ini_temp
    history = [current_cost]

    while temperature > stop_temp:
        for _ in range(nIter):
            new_state = neighbor(current_state)
            new_cost = objective(new_state)

            delta_cost = new_cost - current_cost

            
            if delta_cost < 0:
                current_state = new_state
                current_cost = new_cost

                
                if new_cost < best_cost:
                    best_state = new_state
                    best_cost = new_cost

            # Metropolis Criteria
            else:
                try:
                    
                    acceptance_prob = math.exp(-delta_cost / temperature) 
                except OverflowError:
                    acceptance_prob = 0

                if random.random() < acceptance_prob:
                    current_state = new_state
                    current_cost = new_cost
                    
        
        history.append(current_cost)

        
        temperature = temperature * alpha 

    return best_state, best_cost, history