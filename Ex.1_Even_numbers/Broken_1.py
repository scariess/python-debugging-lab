numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = []

for n in numbers:
    # n % 2 == 0 means that if every element in the numbers list when divided by 2 equals to no remainder
    if n % 2 = 0: # 1. Wrong because = assigns a value, should be == for comparison
        even_numbers.append(n)

squared_numbers = []

for n in even_numbers:
    squared_numbers.append(n * 2) # 2. buggy, squaring should be n*n

total = 0

for n in squared_numbers # 3. missing colon
    total += n

print("Even numbers:", even_numbers)
print("Squared numbers:", squared_numbers)
print("Total:", total)

if total > 100:
    print("Large total!")
else # 4. missing colon aswell
    print("Small total!")
