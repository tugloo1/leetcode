from typing import List
from unittest import TestCase


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i = 0
        max_reachable = nums[i]
        for i, element in enumerate(nums):
            if i > max_reachable:
                break
            loc_reachable = i + element
            max_reachable = max(max_reachable, loc_reachable)

        return max_reachable >= len(nums) - 1


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([2,3,1,1,4], True),
            ([3,2,1,0,4], False),
            ([0], True)
        ]

    def test_(self):
        for nums, answer in self.cases:
            self.assertEqual(
                self.s.canJump(nums),
                answer
            )
