#Implement Permutation from scratch (do not use inbuilt methods) - 
#For any data type

def permutations(elements):
    #case 1: if only one element , return it as permutation
    if len(elements)==1:
        return [elements]
    
    #recursive case
    permutation = []
    for i in range(len(elements)):
        #first element
        first = elements[i]
        #remaining elements
        remaining = elements[:i] + elements[i+1:]

        # Generate all permutations of the remaining list
        for p in permutations(remaining):
            permutation.append([first] + p)

    return permutation 

chars = ['A', 'B', 'C']
print("\nPermutations of characters:")
for p in permutations(chars):
    print(p)

chars = ['A']
print("\nPermutations of characters:")
for p in permutations(chars):
    print(p)
