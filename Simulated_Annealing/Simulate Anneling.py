import math
import random

def objective(x):
    # Minimize f(x) = x^2 (Global minimum at x = 0)
    return x**2

def simulated_annealing(start_x, temp=1000, cooling_rate=0.95, min_temp=0.01):
    current_x = start_x
    best_x = current_x

    while temp > min_temp:
        next_x = current_x + random.uniform(-1, 1)
        delta_e = objective(next_x) - objective(current_x)

        if delta_e < 0 or random.random() < math.exp(-delta_e / temp):
            current_x = next_x
            if objective(current_x) < objective(best_x):
                best_x = current_x

        temp *= cooling_rate

    return round(best_x, 4), round(objective(best_x), 4)

if __name__ == "__main__":
    best_x, best_val = simulated_annealing(start_x=10)
    print(f"Best Solution: x = {best_x}, f(x) = {best_val}")

