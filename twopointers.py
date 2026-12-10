# You are given the following sorted list:
#   [10, 20, 30, 40, 50]
# Create a program that:
#   1. Asks the user to enter a target sum.
#   2. Uses two pointers to find two numbers in the list whose sum equals the target.
#   3. Prints True if a matching pair is found, else False
# Example:
#   Target sum: 70
#   Found pair
# Requirement: Use two pointers.

# Variable dictionary:
# array =  the list to use two pointers on
# target = The target value we are looking

# The function checks if there any pair exist that give the target value
def twoSum(array, target):
    n = len(array)

    for i in range(n):
        # For each element array[i], check every other element array[j] that comes after it
        for j in range(i + 1, n):
            # Check if the sum of the current pair equals the target
            if array[i] + array[j] == target:
                # If the pair is found after checking
                return True
    # If no pair is found after checking
    return False

numberlist = [10, 20, 30, 40, 50]
targetsum = int(input("Target sum: "))

if twoSum(numberlist, targetsum):
    print("Found pair")
else:
    print("No such pair exists")










