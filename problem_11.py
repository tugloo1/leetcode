from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = 0
        while left != right:
            left_height, right_height = height[left], height[right]
            area = min(left_height, right_height) * (right - left)
            max_area = max(max_area, area)
            if left_height < right_height:
                left += 1
            elif right_height < left_height:
                right -= 1
            else:
                # It is the same. You can't do any better.
                break

        return max_area


if __name__ == '__main__':
    print(Solution().maxArea([1,3,2,5,25,24,5]))