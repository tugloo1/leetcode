class Solution:
    # def threeSum(self, nums: list[int]) -> list[list[int]]:
    #     count_dict = {}
    #     for i in nums:
    #         if i in count_dict:
    #             count_dict[i] += 1
    #         else:
    #             count_dict[i] = 1
    #
    #     output = set()
    #
    #     for i, element in enumerate(nums):
    #         count_dict[element] -= 1
    #         for j, element2 in enumerate(nums[i + 1:]):
    #             # element + element2 + target = 0
    #             # target = 0 - element - element2
    #             target = 0 - element - element2
    #             count_dict[element2] -= 1
    #             if target in count_dict and count_dict[target] > 0:
    #                 a = [element, element2, target]
    #                 a.sort()
    #                 output.add(tuple(a))
    #             count_dict[element2] += 1
    #     real = [list(o) for o in output]
    #     return real

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        output = set()
        for i, num in enumerate(nums):
            #Loop invariant: If the sum exists, it will be in between left and right
            if i == len(nums) - 1:
                break
            left = i + 1
            right = len(nums) - 1
            target = 0 - num
            while left != right:
                p_sum = nums[left] + nums[right]
                if p_sum == target:
                    output.add((num, nums[left], nums[right]))
                    left += 1
                elif p_sum < target:
                    left += 1
                else:
                    right -= 1

        return [list(o) for o in output]




if __name__ == '__main__':
    s = Solution()
    print(s.threeSum([-1,0,1,2,-1,-4]))
    # print(s.threeSum([1,2,-2,-1]))