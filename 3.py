#Convert and integer to binary equivalent, take a random position, 
#check if the position is 0 or 1 and print true or false accordingly

import random

# Taking input from user
num = int(input("Enter an integer: "))

# Converting to binary string 
binary = bin(num)[2:]
print(f"Binary equivalent of {num} is: {binary}")

# Taking a random position to check for 1 or 0
position = random.randint(0, len(binary) - 1)
print(f"Random bit position chosen: {position}")
bit = binary[-(position + 1)]

# Print True if bit is '1', False otherwise
if bit == '1':
    print("True (bit is 1)")
else:
    print("False (bit is 0)")
