from unittest import TestCase
from typing import List


class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        possible = sum(nums)
        player1 = self.top_down_dp(nums, 0, len(nums) - 1, True, {})
        player2 = possible - player1
        return player1 >= player2

    def top_down_dp(self, nums, i, j, player1: bool, memo: dict) -> int:
        # X(i, j, is_player1): The maximum points player1 can win from [i, j] coins
        # Relation: max[ (i+1, j, not player1), (i, j+1, not player1)
        # Relation:  min [ (i+1, j, player1), (i, j + 1, player1) ]
        # Basecase: if i == j, return nums[i], else 0
        t = (i, j)
        if t in memo:
            return memo[t]
        if i == j:
            return nums[i] if player1 else 0
        if player1:
            memo[t] = max(nums[i] + self.top_down_dp(nums, i+1, j, False, memo),
                          nums[j] + self.top_down_dp(nums, i, j - 1, False, memo))
        else:
            memo[t] = min(self.top_down_dp(nums, i+1, j, True, memo), self.top_down_dp(nums, i, j - 1, True, memo))

        return memo[t]

    def bottom_up_dp(self, nums):
        pass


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