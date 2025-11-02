#Implement Karatusba Algorithm for multiplication of 2 long integers

def karatsuba(x, y):
    #only if both nos are less than 10
    if x < 10 or y < 10:
        return x * y

    # Find the number of digits in the larger number
    n = max(len(str(x)), len(str(y)))
    m = n // 2  # midpoint

    # Split the digit sequences at the midpoint
    high1, low1 = divmod(x, 10**m)
    high2, low2 = divmod(y, 10**m)

    # Recursively calculate three products
    z0 = karatsuba(low1, low2)
    z1 = karatsuba((low1 + high1), (low2 + high2))
    z2 = karatsuba(high1, high2)

    # Combine the results using the Karatsuba formula
    return (z2 * 10**(2 * m)) + ((z1 - z2 - z0) * 10**m) + z0

num1 = 12345678
num2 = 87654321

result = karatsuba(num1, num2)
print(f"{num1} × {num2} = {result}")
print("Verification:", num1 * num2)
