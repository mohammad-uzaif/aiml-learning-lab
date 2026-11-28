def print_digits(n):
    while n > 0:
        digit = n % 10  # Gets the rightmost digit
        print(digit)
        n = n // 10  # Removes the rightmost digit (integer division)


# Example usage:
# alpha
print_digits(312)