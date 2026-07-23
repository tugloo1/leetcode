from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        # Approach1: USE DFS. 2^n
        # DP: X(i, target) -> The number of ways you can reach target starting from ith interval
        # Original problem X(0, original_target)
        # Recurrence: count = X(i+1, target + nums[i]) + X(i+1, target - nums[i])
        # base case: if i == n: return 1 if target == 0 else 0

        memo = {}
        def dp(i, target):
            t = (i, target)
            if t in memo:
                return memo[t]
            if i == n:
                return 1 if target == 0 else 0
            memo[t] = dp(i+1, target + nums[i]) + dp(i+1, target - nums[i])
            return memo[t]
        return dp(0, target)

    # def findTargetSumWays(self, nums: List[int], target: int) -> int:
    #     n = len(nums)
    #     current_nums = []
    #     count = 0
    #
    #     def dfs(i, current_sum):
    #         nonlocal count
    #         # apply expression to
    #         if len(current_nums) == n:
    #             if current_sum == target:
    #                 count += 1
    #             return
    #         neis = [nums[i], - 1 *nums[i]]
    #         for nei in neis:
    #             current_nums.append(nei)
    #             dfs( i+ 1, current_sum + nei)
    #             current_nums.pop(-1)
    #
    #     dfs(0, 0)
    #     return count