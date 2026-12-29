fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

def count_fruits(fruits):
    counts = {}

    for fruit in fruits: # 1/3
        # 2/3 corrected the if condition
        if fruit in counts:
            counts[fruit] += 1 
        else:
            counts[fruit] = 1 

    return counts # 3/3

result = count_fruits(fruits)

print(result)
