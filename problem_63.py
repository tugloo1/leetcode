from typing import List
from unittest import TestCase

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        r = len(obstacleGrid)
        c = len(obstacleGrid[0])
        return self.dp_top_down(r-1, c-1, obstacleGrid, {})
        pass

    def dp_top_down(self, i, j, grid, memo)-> int:
        # X(i, j) = The number of ways to get to (i, j)
        # Recurrence/relation X(i, j) = X_left(i-1, j) + X_up(j-1), opposite of right and down

        # Base case: if grid[i][j] == 1: return 0
        # Base case: if i == 0 or j == 0: return 1
        t = (i, j)
        if t in memo:
            return memo[t]
        if grid[i][j] == 1: return 0
        if i == 0 and j > 0:
            memo[t] = self.dp_top_down(i, j -1 , grid, memo)
            return memo[t]
        elif i > 0 and j == 0:
            memo[t] = self.dp_top_down(i - 1, j, grid, memo)
            return memo[t]
        elif i == 0 and j == 0:
            memo[t] = 1
            return 1
        if i == 0 or j == 0: return 1
        memo[(i, j)] = self.dp_top_down(i - 1, j, grid, memo) + self.dp_top_down(i, j - 1, grid, memo)
        return memo[(i, j)]


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            # ([[0,0,0],[0,1,0],[0,0,0]], 2),
            # ([[0,1],[0,0]],  1),
            ([[1,0]], 0)
        ]

    def test_dp_top_down(self):
        for grid, correct in self.cases:
            self.assertEqual(
                self.s.uniquePathsWithObstacles(grid),
                correct
            )