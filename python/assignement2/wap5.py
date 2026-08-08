num = 1234678910
total = 0

# Convert number to text so we can loop through each digit
for digit in str(num):
    total += int(digit)  # Convert back to number and add to total

print("Sum of digits:", total)
# Output: 10