from heapq import heappush, heappop, heapify

def min_cost(ropes):
    """
    Calculates the minimum cost to connect all ropes into one.
    Uses a min-heap to repeatedly connect the two smallest ropes.
    
    Args:
        ropes (list[int]): A list of integers representing rope lengths.
    
    Returns:
        int: The minimum total cost to connect all ropes, or 0 if the list is empty or has one element.
    """
    # Handle edge cases
    if not ropes or len(ropes) <= 1:
        return 0
    
    # Initialize a min-heap
    heap = ropes.copy()  # Copy input to avoid modifying it
    heapify(heap)        # Convert list to heap in O(n)
    
    total_cost = 0
    
    # Repeatedly connect the two smallest ropes until one rope remains
    while len(heap) > 1:
        # Get the two smallest ropes
        first = heappop(heap)
        second = heappop(heap)
        # Calculate cost of connecting them
        cost = first + second
        # Add cost to total
        total_cost += cost
        # Add the combined rope back to the heap
        heappush(heap, cost)
    
    return total_cost

# Test the function
def main():
    ropes = [4, 3, 2, 6]
    print(f"Input: {ropes}")
    print(f"Minimum cost: {min_cost(ropes)}")  # Expected output: 29

if __name__ == "__main__":
    main()