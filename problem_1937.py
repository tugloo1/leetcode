from typing import List
from unittest import TestCase

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        max_score = 0
        memo = {}
        for i in range(len(points[0])):
            max_score = max(max_score, self.dp_top_down(0, i, points, memo))
        return max_score

    def dp_top_down(self, i, j, points, memo) -> int:
        t = (i, j)
        cols = len(points[0])
        if t in memo: return memo[t]
        if i == len(points) - 1:
            memo[t] = points[i][j]
            return memo[t]
        max_points = 0
        for k in range(0, cols):
            local_score = points[i][j] + self.dp_top_down(i + 1, k, points, memo) - abs(k -j )
            max_points = max(max_points, local_score)

        memo[t] = max_points
        return memo[t]

        # X(i, j) # The number of max points I can get if I was forced to choose (i, j) and ignoring everyhting avoe
        # Relation: for k from 0 : num of cols - 1
        # X(i, j) = max(X(i+1, k) * abs(k - j) for k: [0..num_of_cols - 1]
        # Base case: if i == len(points) - 1: return points[i][j]

class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([[1, 2, 3], [1, 5, 1], [3, 1, 1]], 9),
            ([[1,5],[2,3],[4,2]], 11)
        ]

    def test_(self):
        for i, correct in self.cases:
            self.assertEqual(
                self.s.maxPoints(i),
                correct
            )