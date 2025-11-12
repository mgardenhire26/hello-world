# Define the isSorted function
def isSorted(list):
    # Check if the list is empty or has only one element
    if len(lst) <= 1:
        return True
    # Loop through the list and compare each item with its successor
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True

# Short tester program
if __name__ == "__main__":
    # Sample lists to test
    test_lists = [
        [],
        [1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1, 2, 2, 3],
        [3, 2, 2, 1],
        [10,20, 30, 25, 40]
    ]

    # Test the isSorted function on each list
    for lst in test_lists:
        print(f"List: {lst} -> isSorted: {isSorted(lst)}")

        
