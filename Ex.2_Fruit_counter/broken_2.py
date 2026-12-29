fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]

def count_fruits(fruits):
    counts = {}

    for fruit in fruit: # Should be fruit in fruit(s), so the loop iterates through the fruits list
        if fruit in counts:
            counts[fruit] = 1 # Reversed conditions, if fruit is in counts alrdy it should add the count by 1 which should be counts[fruit] += 1
        else:
            counts[fruit] += 1 # If the fruit isnt in the dictionary yet, initialize its count to 1

    return count # count doesn't exist the correct dictionary variable is count(s)

result = count_fruits(fruits)

print(result)
