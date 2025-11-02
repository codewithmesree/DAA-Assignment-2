# Get input from user on 2 matrix and multiply them

# Taking user input for the first matrix
r1 = int(input("Enter number of rows in Matrix A: "))
c1 = int(input("Enter number of columns in Matrix A: "))
print("Enter elements of Matrix A row by row:")
A = []
for i in range(r1):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    A.append(row)

# Input matrix B
r2 = int(input("\nEnter number of rows in Matrix B: "))
c2 = int(input("Enter number of columns in Matrix B: "))
print("Enter elements of Matrix B row by row:")
B = []
for i in range(r2):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    B.append(row)

# Check if multiplication is possible
if c1 != r2:
    print("\nMatrix multiplication not possible! Columns of A must equal rows of B.")
else:
    result = [[0 for _ in range(c2)] for _ in range(r1)]

    # Perform multiplication
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] += A[i][k] * B[k][j]

    print("\nResultant Matrix (A x B):")
    for row in result:
        print(row)

