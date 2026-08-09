# Given tuple of integers
numbers = (12, 7, 19, 24, 33, 40, 51, 88)

# Creating tuples for even and odd numbers using generator expressions
even_numbers = tuple(num for num in numbers if num % 2 == 0)
odd_numbers = tuple(num for num in numbers if num % 2 != 0)

# Output the results
print("Original Tuple:", numbers)
print("Even Numbers Tuple:", even_numbers)
print("Odd Numbers Tuple:", odd_numbers)