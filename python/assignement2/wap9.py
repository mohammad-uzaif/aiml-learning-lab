def is_prime(n):
    # Base case: numbers less than 2 are not prime
    if n < 2:
        return False

    # Check for factors in the range [2, n-1]
    for i in range(2, n):
        if n % i == 0:
            return False  # Divided evenly, so it's non-prime

    return True  # No factors found, so it's prime


# Example usage / Test cases:
print(is_prime(7))  # Returns True
print(is_prime(9))  # Returns False
print(is_prime(2))  # Returns True
print(is_prime(1))  # Returns False