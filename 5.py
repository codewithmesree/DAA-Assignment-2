#Implement Knapsack problem for 6 items, using brute force methodology 
#(Use Binary representation to represent items in the sack)

#defining the items and the value of weights
values =  [12,34,76,45,90,32]   
weights = [1, 3, 4, 5, 6, 7]         
capacity = 15                        
n = len(values)

max_value = 0
best_combination = None

#Loop over all combinations
for i in range(2 ** n):  
    # Convert to binary string with n bits
    binary = format(i, f'0{n}b') 
    total_weight = 0
    total_value = 0
    combination = []

    #Check which items are included
    for j in range(n):
        if binary[j] == '1':  
            total_weight += weights[j]
            total_value += values[j]
            combination.append(j + 1)  
    
    # Check if valid and better than previous
    if total_weight <= capacity and total_value > max_value:
        max_value = total_value
        best_combination = (binary, total_weight, total_value, combination)

print("Best combination (binary):", best_combination[0])
print("Items included:", best_combination[3])
print("Total weight:", best_combination[1])
print("Maximum value:", best_combination[2])
