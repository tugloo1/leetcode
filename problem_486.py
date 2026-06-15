from unittest import TestCase
from typing import List


class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        possible = sum(nums)
        player1 = self.top_down_dp(nums, 0, len(nums) - 1, True, {})
        player2 = possible - player1
        return player1 >= player2

    def top_down_dp(self, nums, i, j, player1: bool, memo: dict):
        t = (i, j, player1)
        if t in memo:
            return memo[t]
        if i == j:
            if player1:
                memo[t] = nums[i]
            else:
                memo[t] = 0
            return memo[t]
        if player1:
            c1 = nums[i] + self.top_down_dp(nums, i + 1, j, False, memo)
            c2 = nums[j] + self.top_down_dp(nums, i, j - 1, False, memo)
            memo[t] = max(c1, c2)
        else:
            c1 = self.top_down_dp(nums, i + 1, j, True, memo)
            c2 = self.top_down_dp(nums, i,  j - 1, True, memo)
            memo[t] = min(c1, c2)
        return memo[t]


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([1,5,2], 3),
            ([1,5,233,7], 234)
        ]

    def test_top_down_dp(self):
        for coins, output in self.cases:
            self.assertEqual(output, self.s.top_down_dp(coins, 0, len(coins) - 1, True, {}))