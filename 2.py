# Implement Combinations from scratch (do not use inbuilt methods)
# For any data type

def combinations(elements, r):
    # Base cases
    if r == 0:
        return [[]]  # one combination: the empty set
    if len(elements) < r:
        return []  # not enough elements

    result = []  # renamed from 'combinations' to avoid shadowing

    # Case 1: include the first element
    first = elements[0]
    for combo in combinations(elements[1:], r - 1):
        result.append([first] + combo)

    # Case 2: exclude the first element
    for combo in combinations(elements[1:], r):
        result.append(combo)

    return result


# Example 1: integers
nums = [1, 2, 3, 4]
print("Combinations of numbers (r=2):")
for c in combinations(nums, 2):
    print(c)