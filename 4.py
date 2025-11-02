#Solve travelling salesman problem with 5 cities, 
#use brute force methodology

from itertools import permutations

# initialise a dictionary with the individual distance b/w cities
distances = {
    ('A','B'):10,
    ('A','C'):15,
    ('A','D'):20,
    ('A','E'):25,
    ('B','C'):35,
    ('B','D'):30,
    ('B','E'):45,
    ('C','D'):12,
    ('C','E'):18,
    ('D','E'):50,
}

# calculate distance from both directions
#in dict, we only hv distance in one direction but we need to deal
#with both - eg. from A->B and B->A 
def get_distance(city1, city2): #eg. A->B
    if (city1, city2) in distances:
        return distances[(city1, city2)]    #B->A
    elif (city2, city1) in distances:
        return distances[(city2, city1)]
    else:
        return float('inf')  # cities not found

# calculate total distance for a given route
def total_distance(route):
    total_distance = 0
    for i in range(len(route) - 1):
        total_distance += get_distance(route[i], route[i+1])
    # return to the start city
    total_distance += get_distance(route[-1], route[0])
    return total_distance

# generate all possible routes (brute force)
#5 cities so no of possible permutations is 5! = 120
cities = ['A', 'B', 'C', 'D', 'E']
all_routes = permutations(cities)

min_distance = float('inf')
best_route = None

for route in all_routes:
    dist = total_distance(route)
    if dist < min_distance:
        min_distance = dist
        best_route = route

# display result
print("Shortest route:", ' -> '.join(best_route))
print("Minimum distance:", min_distance)
