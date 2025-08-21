# Minimum Rope Cost

A Python implementation of the minimum rope cost problem using a greedy algorithm with a min-heap data structure.

## Problem Description

Given a list of rope lengths, find the minimum cost to connect all ropes into a single rope. The cost of connecting two ropes is equal to the sum of their lengths.

### Example

For ropes with lengths `[4, 3, 2, 6]`:
- Connect ropes of length 2 and 3 → cost: 5, remaining: `[4, 5, 6]`
- Connect ropes of length 4 and 5 → cost: 9, remaining: `[6, 9]`
- Connect ropes of length 6 and 9 → cost: 15, remaining: `[15]`
- **Total minimum cost: 5 + 9 + 15 = 29**

## Algorithm

The solution uses a **greedy approach** with a **min-heap**:

1. Convert the list of rope lengths into a min-heap
2. While there are more than one rope:
   - Extract the two smallest ropes from the heap
   - Calculate the cost of connecting them (sum of their lengths)
   - Add this cost to the total
   - Insert the combined rope back into the heap
3. Return the total cost

**Time Complexity:** O(n log n) where n is the number of ropes
**Space Complexity:** O(n) for the heap storage

## Files

- `main.py` - Main implementation with detailed documentation and example usage
- `test.py` - Test cases and alternative implementation
- `README.md` - This documentation file

## Usage

### Running the main program:

```bash
python main.py
```

This will run the example with ropes `[4, 3, 2, 6]` and output:
```
Input: [4, 3, 2, 6]
Minimum cost: 29
```

### Running tests:

```bash
python test.py
```

This will run all test cases and verify the implementation is correct.

### Using the function in your code:

```python
from main import min_cost

ropes = [4, 3, 2, 6]
cost = min_cost(ropes)
print(f"Minimum cost: {cost}")  # Output: 29
```

## Test Cases

The implementation handles various edge cases:

- **Empty list:** Returns 0 (no cost to connect zero ropes)
- **Single rope:** Returns 0 (no cost to connect one rope)
- **Two ropes:** Returns their sum
- **Multiple ropes:** Uses the greedy algorithm

Test cases include:
- `[4, 3, 2, 6]` → Expected: 29
- `[1, 2]` → Expected: 3
- `[]` → Expected: 0
- `[5]` → Expected: 0
- `[1, 2, 3, 4, 5]` → Expected: 33

## Key Concepts

- **Greedy Algorithm:** Always choosing the locally optimal solution (connecting the two smallest ropes)
- **Min-Heap:** Efficient data structure for repeatedly finding the minimum elements
- **Dynamic Programming Alternative:** This problem can also be solved using dynamic programming, but the greedy approach is more efficient

## Requirements

- Python 3.x
- No external dependencies (uses built-in `heapq` module)
