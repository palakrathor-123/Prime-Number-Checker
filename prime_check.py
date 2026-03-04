import math

def is_prime(number):
    """
    Checks if a number is a prime number.
    
    Args:
        number (int): The number to check.
        
    Returns:
        bool: True if the number is prime, False otherwise.
    """
    # Prime numbers must be greater than 1
    if number <= 1:
        return False
    # Check for factors from 2 up to the square root of the number
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False # Found a factor, not prime
    return True # No factors found, it is prime

# Example Usage with User Input
user_input = input("Enter a number to check: ")
num = int(user_input)

if is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")