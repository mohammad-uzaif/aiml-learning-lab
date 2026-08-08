def count_digits(n):
    # Handle negative numbers by converting to positive
    n = abs(n)

    # Handle the special case where n is 0
    if n == 0:
        return 1

    count = 0
    while n > 0:
        n = n // 10  # Remove the rightmost digit
        count += 1  # Increment digit count

    return count


# Example usage:
result = count_digits(316662)
print(result)  # Output: 3