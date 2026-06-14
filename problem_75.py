from typing import List


class Solution:
    @staticmethod
    def get_lefter_value(left_pointer, nums):
        if left_pointer == 0:
            return 0
        return nums[left_pointer - 1]

    def get_right_value(self, right_pointer, nums):
        if right_pointer == len(nums) - 1:
            return 2
        return nums[right_pointer + 1]

    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left_pointer = 0
        right_pointer = len(nums)-1
        middle_pointer = 0

        while left_pointer <= right_pointer:
            left, right = nums[left_pointer], nums[right_pointer]
            lefter_value = self.get_lefter_value(left_pointer, nums)
            righter_value = self.get_right_value(right_pointer, nums)
            if lefter_value == left:
                left_pointer += 1
            else:
                if left > lefter_value:
                    if left < righter_value:
                        # Found the middle
                        middle_pointer = left_pointer
                        left_pointer += 1
                    elif left == righter_value:
                        nums[left_pointer], nums[right_pointer] = nums[right_pointer], nums[left_pointer]
                        right_pointer -= 1
                else:
                    # Left is less than lefter_value. Gotta update middle
                    nums[left_pointer], nums[middle_pointer] = nums[middle_pointer], nums[left_pointer]
                    left_pointer += 1
                    middle_pointer += 1
        return


if __name__ == '__main__':
    a = [2,0,1]
    s = Solution()
    s.sortColors(a)
    print(a)
