from unittest import TestCase
from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)
        if n == 1:
            return nums[0]
        #1 Assume first house is part of solution. So find the answer from 2 to n-2
        #2 Assume first house is not part of solution, so find answer from 1 to n-1
        c1 = nums[0] + self.rob_bottom_up(nums, 2, n - 2) # n-2 length
        c2 = self.rob_bottom_up(nums, 1, n-1) # n - 1
        return max(c1, c2)

    def rob_bottom_up(self, nums, start, end) -> int:
        sub_length = end - start + 1
        if sub_length == 0:
            return 0
        memo = {end + 1: 0, end + 2: 0}

        for i in reversed(range(start, end + 1)):
            c1 = nums[i] + memo[i + 2]
            c2 = memo[i+1]
            memo[i] = max(c1, c2)
        return memo[start]



if __name__ == '__main__':
    s = Solution()
    a = [2,3,2]
    b = [1,2,3,1]
    c = [5, 1]
    d = [1, 5]
    print(s.rob(a))
    print(s.rob(b))
    print(s.rob(c))
    print(s.rob(d))