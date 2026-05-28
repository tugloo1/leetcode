import bisect
from typing import List


class Solution:
    def find_smallest_element_index(self, nums):
        # Only rotated arrays
        left, right = 0, len(nums) - 1

        while (right - left) > 1:
            mid = int((right + left) / 2)
            if nums[mid] > nums[left]:
                left = mid
            else:
                right = mid
        return right

    def search(self, nums: List[int], target: int) -> int:
        if nums[0] < nums[-1]:
            spliced = nums
            t = bisect.bisect_left(nums, target)
            k = 0
        else:
            k = self.find_smallest_element_index(nums)
            if target >= nums[k] and target <= nums[-1]:
                spliced = nums[k:]
                t = bisect.bisect_left(spliced, target)
            else:
                spliced = nums[0:k]
                k = 0
                t = bisect.bisect_left(spliced, target)
        if t < len(spliced) and spliced[t] == target:
            return k + t
        else:
            return -1


if __name__ == '__main__':
    # print(Solution().search([4,5,6,7,0,1,2], 0))
    # print(Solution().search([1,3], 4))
    print(Solution().search([3,1], 3))
    # print(Solution().search([1], 0))
    # o = find_smallest_element_index([4, 5, 6, 7, 8, 9,10, 0 ,1, 2])
