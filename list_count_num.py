#Write a Python program to count how many times a given element appears in a list.

size = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(size):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("Your list:", numbers)
# doing via dictionary
counts = {}

for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

print(counts)
# Output: {1: 2, 2: 3, 3: 1, 4: 2, 5: 1}

