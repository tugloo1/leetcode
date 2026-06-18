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
        elif i + 1 < r:
            left = self.top_down_dp(i + 1, j, dungeon, memo)
            opts.append(left)
        a = dungeon[i][j]
        if not opts:
            min_energy_required = -1 * a
        else:
            min_energy_required = min(opts) - a
        if min_energy_required < 0:
            memo[t] = 1
        else:
            memo[t] = min_energy_required
        return memo[t]



class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            # ([[2,-3]], 2),
            ([[-2, 5, -3]], 3),
            # ([[-2,-3,3],[-5,-10,1],[10,30,-5]], 7)
        ]

    def test_(self):
        for dungeon, correct in self.cases:
            self.assertEqual(
                self.s.calculateMinimumHP(dungeon),
                correct
            )


