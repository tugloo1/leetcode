from typing import List
from unittest import TestCase


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        return self.dp_top_down(nums, 0, total/2, {})

    def dp_top_down(self, nums, i, target, memo):
        # subproblem: X(i, t): if subproblem with ith element can sum to t
        # Base cases: X(n
        t = (i, target)
        if t in memo:
            return memo[t]
        if i == len(nums):
            memo[t] = target == 0
            return memo[t]
        if target < 0:
            return False
        if target == nums[i]:
            memo[t] = True
        else:
            c1 = self.dp_top_down(nums, i+1, target, memo)
            c2 = self.dp_top_down(nums, i+1, target- nums[i], memo)
            memo[t] = c1 or c2
        return memo[t]


class SolutionTest(TestCase):
    def test_a(self):
        a = [1, 5, 11, 5]
        self.assertTrue(Solution().canPartition(a))

    def test_b(self):
        b = [1, 2, 3, 5]
        self.assertFalse(Solution().canPartition(b))
