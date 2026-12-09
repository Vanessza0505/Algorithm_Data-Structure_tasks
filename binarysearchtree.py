# Create a program that builds a Binary Search Tree using the following numbers:
#   [50, 30, 70, 20, 40, 60, 80]
# The program should:
#   1. Insert all numbers into the Binary Search Tree.
#   2. Ask the user to enter a number to search for.
#   3. Search for the given number in the tree.
#   4. If the number is found, print that the number exists in the tree.
#   5. If the number is not found, print that the number does not exist in the tree.
# Example:
#   Number to search for: 40
#   The number can be found in the tree!
# Requirement: Use your own Node class and implement a search function.


# Variable dictionary:
# key = value of the node (30, 40, 15, 10, anything)
# root = starting node, that has no parent
# node = a part of the BST that has 0 or 1 left, and 0 or 1 right children.
#        The left should be smaller, the right should be bigger than the node's value
#        Each children is a node too, with left-right children aswell.

# Creates a class called Node, that has 3 variables: left, right, val (value):
# Left is the left children, another node, right is the same on the right and value is value.
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

# We give a key (value), and the function goes through the tree trying to find a position for it.
def insert(root, key):
    if root is None:
        return Node(key)
    if root.val == key:
        return root
    if root.val < key:
        root.right = insert(root.right, key)
    else:
        root.left = insert(root.left, key)
    return root

# Prints the contents, sorted from lowest to highest.
def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)

# Searches for the given value in the tree defined by root, returns None if the value cant be found, returns a Node if it can.
def search(root, key):
    if root is None or root.val == key:
        return root
    
    if root.val < key:
        return search(root.right, key)

    return search(root.left, key)

# Creates a root called r with the value of 50, then inserts 30, 70, 20, 40, 60 and 80 to the tree using the insert function
r = Node(50)
r = insert(r, 30)
r = insert(r, 70)
r = insert(r, 20)
r = insert(r, 40)
r = insert(r, 60)
r = insert(r, 80)

inorder(r)

usernumber = int(input("\nNumber to search for: "))

if search(r, usernumber):
    print("The number can be found in the tree!")
else:
    print("The number does not exist in the tree!")
