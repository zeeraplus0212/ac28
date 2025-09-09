# Get user input
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end  of the range: "))

square = [x**2 for x in range(start, end + 1)]

even = [x for x in square if x % 2 == 0]
odd = [x for x in square if x % 2 != 0]

# Display results
print("\nAll square values:")
print(square)

print("\nEven square values")
print(even)

print("\nOdd square values")
print(odd)