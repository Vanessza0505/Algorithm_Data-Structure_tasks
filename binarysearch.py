# You are given the following sorted list:
#   [3, 7, 12, 18, 24, 31, 39, 45, 52, 60]
# Create a program that:
#   1. Asks the user to enter a number.
#   2. Searches for the number using Binary Search.
#   3. If the number is found, prints its index.
#   4. If the number is not found, prints that the number does not exist in the list.
# Example:
#   Number to search for: 31
#   Number index: 5
# Requirement: Implement your own search function. Do not use list.index() or the in operator.

# Variable dictionary:
# array = the list to use binary search on
# numToFind = number to find inside array
# lowIndex = the lowest index of the search
# highIndex = the highest index of the search
#             every loop either highIndex or lowIndex is set to +1 or -1 of the midIndex (explained below)
# midIndex = calculated at every loop, the median of the current lowIndex and highIndex

# Takes the list provided (MUST BE ordered from lowest to highest) and the number to find, then calculates the lowest and highest the search can go in the list
# In the while loop, it calculates the median, the middle index of the list and compares its value to the number we are searching for
# If they are the same: return the index
# If not:
#   If the number is higher then the middle: it sets the lowest index to the median plus 1 (to use the right side of the list), and restarts the loop -> calculate new median, check the values
#   If the number is smaller: it sets the highest index to median minus 1, then restarts (this makes it use the left side of the list)
# If the loop fails to find it (the lowest is no more smaller or equals to the highest): return -1
def binarySearch(array, numToFind):
    lowIndex = 0
    highIndex = len(array) - 1
    while lowIndex <= highIndex:
        midIndex = lowIndex + (highIndex - lowIndex) // 2
        
        if array[midIndex] == numToFind:
            return midIndex
        elif array[midIndex] < numToFind:
            lowIndex = midIndex + 1
        else:
            highIndex = midIndex - 1

    return -1

numberlist = [3, 7, 12, 18, 24, 31, 39, 45, 52, 60]

numberToSearchFor = int(input("Number to search for: "))

result = binarySearch(numberlist, numberToSearchFor)

if result != -1:
    print("Number index: ", result)
else:
    print("The number does not exist in the list.")
