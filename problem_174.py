from typing import List
from unittest import TestCase

class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        memo = {}
        a = 1 + self.top_down_dp(0, 0, dungeon, memo)
        return a

    def top_down_dp(self, i, j, dungeon, memo):
        # X(I, j) = The amount of health I need such that if I started at room (i, j), i can make it to thend
        # Recurrence: -dungeon[i][j] + min(right_room_min, bottom_room_min)
        t = (i, j)
        if t in memo:
            return memo[t]
        r = len(dungeon)
        c = len(dungeon[0])
        # Bases Cases

        opts = []
        if j + 1 < c:
            right = self.top_down_dp(i, j + 1, dungeon, memo)
            opts.append(right)
        if i + 1 < r:
            bottom = self.top_down_dp(i + 1, j, dungeon, memo)
            opts.append(bottom)
        a = dungeon[i][j]

        if opts == []: opts.append(0)

        min_energy = -1 * a + min(opts)
        if min_energy < 0:
            min_energy = 0
        memo[t] = min_energy
        return memo[t]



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


