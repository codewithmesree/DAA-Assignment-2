# Implement Knapsack Problem using Brute Force (Combinations approach)

# defining the value and weights of items
values =  [10, 20, 30, 40, 50, 60]   
weights = [1, 3, 4, 5, 6, 7]         
capacity = 15                        
n = len(values)

# Step 2: Create a function to generate combinations from scratch
def generate_combinations(elements, r):
    # Base cases
    if r == 0:
        return [[]]
    if len(elements) < r:
        return []

    result = []

    # Include the first element
    first = elements[0]
    for combo in generate_combinations(elements[1:], r - 1):
        result.append([first] + combo)

    # Exclude the first element
    for combo in generate_combinations(elements[1:], r):
        result.append(combo)

    return result

#Checking all combinations of all possible sizes
max_value = 0
best_combo = []
items = list(range(n))

for r in range(1, n + 1):  # trying all combination lengths (1 to n)
    for combo in generate_combinations(items, r):
        total_weight = sum(weights[i] for i in combo)
        total_value = sum(values[i] for i in combo)
        
        # Check if wt is better than prev or equal to capacity
        if total_weight <= capacity and total_value > max_value:
            max_value = total_value
            best_combo = combo

print("Best combination of item indices:", best_combo)
print("Items included (1-based):", [i + 1 for i in best_combo])
print("Total weight:", sum(weights[i] for i in best_combo))
print("Maximum value:", max_value)