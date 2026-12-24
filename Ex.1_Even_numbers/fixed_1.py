numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = []

for n in numbers:
    if n % 2 == 0: # 1. fixed syntax
        even_numbers.append(n)

squared_numbers = []

for n in even_numbers:
    squared_numbers.append(n * n) # 2. fixed logic

total = 0

for n in squared_numbers: # 3. fixed syntax
    total += n

print("Even numbers:", even_numbers)
print("Squared numbers:", squared_numbers)
print("Total:", total)

if total > 100:
    print("Large total!")
else: # 4. fixed syntax
    print("Small total!")

