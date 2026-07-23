from typing import List
from unittest import TestCase

class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        return self.top_down_dp(dungeon)

    def top_down_dp(self, dungeon):
        memo = {}
        r = len(dungeon)
        c = len(dungeon[0])
        min_last = -1 * dungeon[r-1][c-1]
        if min_last <= 0:
            min_last = 1
        else:
            min_last += 1
        memo[(r-1, c-1)] = min_last


        def dp(i, j):
            t = (i, j)
            if t in memo: return memo[t]
            if (i >= r) ^ (j >= c):
                memo[t] = float('inf')
                return memo[t]

            step1 = min(dp(i + 1, j), dp(i, j + 1))
            step2 = -1 * dungeon[i][j]
            step3 = step1 + step2
            if step3 <= 0:
                step3 = 1
            memo[t] = step3
            return step3


        return dp(0, 0)
        # X(i, j) the min amount of health I need if I were to start out at node (i, j) to reach the end
        # min = 1
        # Recurrence: X(i, j) = 1 + min(X(i+1, j), X(i, j+1)) + -1 * dungeon[i][j]
        # Todo think about whether or not it should be 1
        # Base case: if i >= r return positive inf, i j >= c return positive inf



class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([[2,-3]], 2),
            ([[100]], 1),
            ([[-2, 5, -3]], 3),
            ([[-2,-3,3],[-5,-10,1],[10,30,-5]], 7)
        ]

    def test_(self):
        for dungeon, correct in self.cases:
            self.assertEqual(
                self.s.calculateMinimumHP(dungeon),
                correct
            )


