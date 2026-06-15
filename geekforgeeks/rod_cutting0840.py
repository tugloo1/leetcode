# User function Template for python3
from unittest import TestCase
from typing import List

class Solution:
    def cutRod(self, price):
        return self.dp_top_down(price, len(price), {})

    def dp_top_down(self, price, l, memo):
        if l in memo:
            return memo[l]
        if l == 0: return 0
        if l == 1: return price[0]
        max_profit = 0
        for i in range(1, l+1):
            local_profit = price[i - 1]
            max_profit = max(max_profit, local_profit + self.dp_top_down(price, l - i, memo))

        memo[l] = max_profit
        return max_profit




class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([1, 5, 8, 9, 10, 17, 17, 20], 22),
            # ([3, 5, 8, 9, 10, 17, 17, 20], 24),
            # ([3], 3)
        ]

    def test_top_down(self):
        for prices, correct in self.cases:
            self.assertEqual(
                correct,
                self.s.cutRod(prices)
            )

