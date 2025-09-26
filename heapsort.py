
# ---------------------------
# HEAPSORT IMPLEMENTATION
# ---------------------------

def heapify(arr, n, i):
    """
    Maintains the max-heap property for a subtree rooted at index i.

    Args:
        arr (list): The array representing the heap.
        n (int): Size of the heap.
        i (int): Root index of the subtree.
    """
    largest = i       # Initialize largest as root
    left = 2 * i + 1  # left child index
    right = 2 * i + 2 # right child index

    # Check if left child exists and is greater than root
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check if right child exists and is greater than current largest
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If largest is not root, swap and continue heapifying
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapsort(arr):
    """
    Performs Heapsort on the given array.

    Args:
        arr (list): The list to be sorted.

    Returns:
        list: Sorted list in ascending order.
    """
    n = len(arr)

    # Build a max-heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # swap current root to end
        heapify(arr, i, 0)               # heapify the reduced heap

    return arr

# Example usage
if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6, 7]
    print("Original array:", arr)
    sorted_arr = heapsort(arr)
    print("Sorted array:", sorted_arr)



