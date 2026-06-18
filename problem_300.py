from typing import List
from unittest import TestCase


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        # return max(self.dp_top_down(nums, i, memo)for i in range(len(nums)))
        return self.dp_bottom_up(nums)

    def dp_top_down(self, nums: List[int], start: int, memo) -> int:
        # X(i): Longest subsequence starting at ith position that contains the ith element
        if start in memo:
            return memo[start]
        # Base Case:
        if start >= len(nums):
            return 0
        c = nums[start]
        longest = 1
        for i in range(start + 1, len(nums)):
            if nums[i] > c:
                longest = max(longest, 1 + self.dp_top_down(nums, i, memo))

        memo[start] = longest
        return longest

    def dp_bottom_up(self, nums):
        a = [1] * len(nums)
        n = len(nums)
        for i in reversed(range(n)):
            for j in range(i, n):
                if nums[j] > nums[i]:
                    a[i] = max(a[i], 1 + a[j])
        return max(a)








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
