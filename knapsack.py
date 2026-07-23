from typing import List

def knapsack(weights: List[int], values: List[int], capacity: int) -> int:

    # X(i) -> Maximum Capacity you can get if you take the ith item.
    # Problem. What if weight[i] > capacity
    # X(i, target) -> The maximum capacity you can get with [i .. n-1] items and target capacity
    # Recurrence: X(i, target) = max( values[i] + X(i+1, target - weights[i], X(i+1, target))
    # Base case: if target == 0:
        # return 0
    # Base case if target < 0 # Return 0
    # Base case target <= 0, return 0
    # if == n - 1: if values[i] <= target return values[i] else 0
    # Original problem X(0, capacity)
    memo = {}
    n = len(weights)
    def dp(i, target) -> int:
        t = (i, target)
        if t in memo:
            return memo[t]
        if target == 0 or i == n:
            memo[t] = 0
            return 0
        if weights[i] <= target:
            memo[t] = max(values[i] + dp(i+1, target - weights[i]), dp(i+1, target))
        else:
            memo[t] = dp(i+1, target)
        return memo[t]

    return dp(0, capacity)

def knapsack_bottom_up(weights, values, capacity):
    array = [[0] * (len(weights) + 1) for _ in range(capacity + 1)]
    # The first plus one is needed if we go out of bounds
    # The second +1 is needed due to 0 indexing
    # array (c, i) = Maximum value attained if we look at just ith item onwards for c capacity

    for i in reversed(range(0, len(weights))):
        for c in range(0, capacity + 1):
            if weights[i] <= c:
                value = values[i]
                new_capacity = c - weights[i]
                array[c][i] = max(value + array[new_capacity][i + 1], array[c][i + 1])
            else:
                array[c][i] = array[c][i+1]
    return array[capacity][0]

'''Tracing
 weights = [1], values = [5], capacity = 10 -> returns 5
 weights = [15], values = [5], capacity = 100 -> return 0
 weights = [1, 2, 3], values = [2, 2, 2], capacity = 2
    first stack: max(1 + dp(1, 1), dp(1, 2))
    second stack: dp(1, 2) -> max(2 + dp(2, 0), dp(2, 2)
    
    third stack: dp(2, 2) 
 


'''

if __name__ == '__main__':
    weights =  [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity =7
    print(knapsack(weights, values, capacity))
    print(knapsack_bottom_up(weights, values, capacity))
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 5
    print(knapsack(weights, values, capacity))
    print(knapsack_bottom_up(weights, values, capacity))
