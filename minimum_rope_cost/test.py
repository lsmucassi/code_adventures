import heapq

def min_cost(ropes):
    if not ropes:
        return 0
    
    # Use a min-heap to store rope lengths
    heapq.heapify(ropes)
    
    total_cost = 0
    
    # While there is more than one rope in the heap
    while len(ropes) > 1:
        # Extract the two smallest ropes
        first = heapq.heappop(ropes)
        second = heapq.heappop(ropes)
        
        # Connect them and add their sum to the total cost
        cost = first + second
        total_cost += cost
        
        # Add the new rope back to the heap
        heapq.heappush(ropes, cost)
        
    return total_cost

def test_min_cost():
    assert min_cost([4, 3, 2, 6]) == 29, "Test case 1 failed"
    assert min_cost([1, 2]) == 3, "Test case 2 failed"
    assert min_cost([]) == 0, "Test case 3 failed"
    assert min_cost([5]) == 0, "Test case 4 failed"
    assert min_cost([1, 2, 3, 4, 5]) == 33, "Test case 5 failed"
    # Explanation for [1, 2, 3, 4, 5]:
    # [1,2,3,4,5] -> [3,3,4,5] (cost 3) -> [4,5,6] (cost 6) -> [6,9] (cost 9) -> [15] (cost 15)
    # Total = 3 + 6 + 9 + 15 = 33
    print("All test cases passed!")

# Run tests
test_min_cost()