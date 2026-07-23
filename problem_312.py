from typing import List
from unittest import TestCase

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        return self.top_down_dp(nums)

    def top_down_dp(self, nums) -> int:
        memo = {}
        n = len(nums)

        def dp(left, right) -> int:
            t = (left, right)
            if t in memo:
                return memo[t]
            if right < left:
                memo[t] = 0
                return 0

            left_multiplier = nums[left - 1] if left - 1 >= 0 else 1
            right_multiplier = nums[right + 1] if right + 1 <= n-1 else 1

            max_coins = float('-inf')
            for k in range(left, right + 1):
                coin_score = left_multiplier * nums[k] * right_multiplier
                left_score = dp(left, k - 1)
                right_score = dp(k + 1, right)
                total = coin_score + left_score + right_score
                max_coins = max(max_coins, total)
            memo[t] = max_coins
            return memo[t]

        return dp(0, len(nums) - 1)

        # nums = [a0, a1, a2  ... an-1]
        # Problem with choosing a_k  is that you can't divide the left and right half
        # nums = [a0, a1, a2, a3]
        # If the correct order is a3(first) a0 a2 a1 (last). What would that look like?
        #    a1 * 1 * 1 -> left [1, a1], right [a1, 1]
        #    a2 * a1 * 1
        #    a0 * 1 * 1
        #    a3 * a2 * 1

        # nums = [a0, a1, a2, a3, a4, a5, a6]
        # order = [a3 -> a5 ]
        # Key insight "when we restore let's say a3, no baloon from [a0, a3) will ever receive points
        # from (a3..an)
        # X(left, right) = maximum score you can attain by checking to see which baloon between and left and right, if popped last would yield the most amount of coins
        # Original problem X(0, n-1)
        # Multipler_left = left - 1, if < 0 -> 1, else nums
        # Multiplier_right = right + 1
        # Recurrence    for k in [left..right]: (TODO) nums[k] * (TODO) + X(left, k -1) + X(k + 1, right)
        # Base cases: if j < i: return 0
                                                    # Then max across all ks




        # [3, 1, 5, 8]
        # [8] => 1 * 8 * 8
        # [3 8] => 1 * 3 * 8
        # subproblem(1, 2, 3, 8)
        # [3, 5, 8]  3 * 5 * 8
        # []

class UnitTest(TestCase):
    def setUp(self):
        self.cases = [
            ([1, 5], 10),
            ([3,1,5,8], 167)
        ]
        self.s = Solution()

    def test_(self):
        for inp, correct in self.cases:
            self.assertEqual(self.s.maxCoins(inp), correct)