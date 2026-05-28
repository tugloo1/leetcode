from typing import List

class Solution:
    def calculate_max(self, iterator) -> int:
        global_max = float('-inf')
        running_prod = 1
        for elem in iterator:
            if elem == 0:
                running_prod = 1
                global_max = max(global_max, 0)
            else:
                running_prod *= elem
                global_max = max(global_max, running_prod)
        return global_max

    def maxProduct(self, nums: List[int]) -> int:
        max1 = self.calculate_max(iter(nums))
        max2 = self.calculate_max(reversed(nums))
        return max(max1, max2)


if __name__ == '__main__':
    print(Solution().maxProduct([2,3,-2,4]))
    print(Solution().maxProduct([-2,0,-1]))