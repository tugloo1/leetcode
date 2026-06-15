from typing import List
from unittest import TestCase


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        return max(self.dp_top_down(nums, i, memo)for i in range(len(nums)))

    def dp_top_down(self, nums: List[int], start: int, memo) -> int:
        if start in memo:
            return memo[start]
        n = len(nums)
        if start == n: return 0
        length = 1
        target = nums[start]
        for j in range(start + 1, n):
            if nums[j] > target:
                length = max(length, 1 + self.dp_top_down(nums, j, memo))
        memo[start] = length
        return length




class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([10,9,2,5,3,7,101,18], 4),
            ([9, 2,5,3,7,101,18], 4),
            ([0,1,0,3,2,3], 4),
            ([0,1,2,3], 4),
            ([7,7,7,7,7,7,7], 1),
            ([4,10,4,3,8,9], 3)
        ]

    def test_top_down(self):
        for case in self.cases:
            self.assertEqual(self.s.lengthOfLIS(case[0]), case[1])
