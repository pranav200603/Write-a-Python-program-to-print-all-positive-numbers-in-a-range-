def print_positive_numbers(start, end):
    print(f"Positive numbers between {start} and {end}:")
    for num in range(start, end + 1):
        if num > 0:
            print(num, end=" ")

# Get range input from user
start_range = int(input("Enter the start of the range: "))
end_range = int(input("Enter the end of the range: "))

print_positive_numbers(start_range, end_range)
