from unittest import TestCase
from typing import List


class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        return self.dp_top_down(nums, target, {})

    def dp_top_down(self, nums,  target, memo):
        # X(target) = Number of possible combinations with target
        # if target == 0:
        #     return 1
        if target in memo:
            return memo[target]
        count = 0
        for num in nums:
            if num < target:
                count += self.dp_top_down(nums, target - num, memo)
            elif num == target:
                count += 1
        memo[target] = count
        return count




class T(TestCase):
    def setUp(self) -> None:
        self.cases = [
            ([1, 2, 3], 4, 7),
            # ([9], 3, 0)
        ]
        self.s = Solution()

    def test_(self):
        for nums, target, correct in self.cases:
            self.assertEqual(
                self.s.combinationSum4(nums, target),
                correct
            )
