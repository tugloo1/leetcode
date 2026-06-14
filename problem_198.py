from typing import List
from unittest import TestCase


class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        return self.rob_si_bottom_up2(nums)

    def rob_si(self, nums, si, memo) -> int:
        if si in memo:
            return memo[si]

        if si == len(nums):
            memo[si] = 0
        elif si == len(nums) - 1:
            memo[si] = nums[si]
        else:
            c1 = nums[si] + self.rob_si(nums, si + 2, memo)
            c2 = self.rob_si(nums, si + 1, memo)
            memo[si] = max(c1, c2)
        return memo[si]

    def rob_si_bottom_up1(self, nums) -> int:
        memo = {}
        memo[len(nums)] = 0
        memo[len(nums) + 1] = 0
        for i in reversed(range(len(nums))):
            c1 = nums[i] + memo[i + 2]
            c2 = memo[i + 1]
            memo[i] = max(c1, c2)
        return memo[0]

    def rob_si_bottom_up2(self, nums) -> int:
        prev1, prev2 = 0, 0
        for i in reversed(range(len(nums))):
            c1 = nums[i] + prev2
            c2 = prev1
            prev2 = prev1
            prev1 = max(c1, c2)
        return prev1

    def rob_si_bottom_up_with_select(self, nums) -> List[int]:
        memo = {}
        memo[len(nums)] = 0
        memo[len(nums) + 1] = 0
        for i in reversed(range(len(nums))):
            c1 = nums[i] + memo[i + 2]
            c2 = memo[i + 1]
            memo[i] = max(c1, c2)
        i = 0
        houses = []
        while i < len(nums):
            if memo[i] == nums[i] + memo[i + 2]:
                houses.append(i)
                i += 2
            else:
                i += 1
        return houses

    def rob_si_top_down_with_select(self, nums: List[int]):
        memo = {}
        self.rob_si(nums, 0, memo)
        memo[len(nums) + 1] = 0

        houses_to_rob = [] # indicies of houses to rob

        house_to_eval = 0
        while house_to_eval < len(nums):
            if memo[house_to_eval] == nums[house_to_eval] + memo[house_to_eval + 2]:
                houses_to_rob.append(house_to_eval)
                house_to_eval += 2
            else:
                house_to_eval += 1
        return houses_to_rob

class HouseRobberTest(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.a = [1, 2, 3, 1]
        self.b = [2, 7, 9, 3, 1]

    def test_rob_si(self):
        memo = {}
        o = self.s.rob_si(self.a, 0, memo)
        self.assertEqual(o, 4)
        o = self.s.rob_si(self.b, 0, {})
        self.assertEqual(o, 12)

    def test_rob_si_bottom_up1(self):
        o = self.s.rob_si_bottom_up1(self.a)
        self.assertEqual(o, 4)
        o = self.s.rob_si_bottom_up1(self.b)

    def test_rob_si_bottom_up2(self):
        o = self.s.rob_si_bottom_up2(self.a)
        self.assertEqual(o, 4)
        o = self.s.rob_si_bottom_up2(self.b)
        self.assertEqual(o, 12)
        self.assertEqual(o, 12)

    def test_rob_si_bottom_up_with_select(self):
        o = self.s.rob_si_bottom_up_with_select(self.a)
        self.assertEqual(o, [0, 2])
        o = self.s.rob_si_bottom_up_with_select(self.b)
        self.assertEqual(o, [0, 2, 4])

    def test_rob_si_top_down_with_select(self):
        o = self.s.rob_si_top_down_with_select(self.a)
        self.assertEqual(o, [0, 2])
        o = self.s.rob_si_top_down_with_select(self.b)
        self.assertEqual(o, [0, 2, 4])

if __name__ == '__main__':
    a = [1, 2, 3, 1] # 4
    b = [2, 7, 9, 3, 1] # 12
    s = Solution()
    print(s.rob_si_bottom_up1(b))
    # print(Solution().rob_with_parent_pointers([1,2, 3, 1]))
    # print(Solution().rob_with_parent_pointers([2,7,9,3,1]))

    pass
