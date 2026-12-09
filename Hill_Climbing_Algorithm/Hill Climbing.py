def objective_function(x):
    # Maximizing f(x) = -x^2 + 4x + 10 (Peak is at x = 2, value = 14)
    return -x**2 + 4*x + 10

def hill_climbing(start_x, step_size=0.1, max_iterations=100):
    current_x = start_x
    current_val = objective_function(current_x)

    for _ in range(max_iterations):
        neighbors = [current_x + step_size, current_x - step_size]
        next_x = max(neighbors, key=objective_function)
        next_val = objective_function(next_x)

        if next_val <= current_val:
            break  # Reached local maximum
        current_x, current_val = next_x, next_val

    return round(current_x, 4), round(current_val, 4)

if __name__ == "__main__":
    best_x, best_val = hill_climbing(start_x=-5)
    print(f"Local Maximum at x = {best_x}, f(x) = {best_val}")

