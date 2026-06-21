from typing import List


class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        if not values: return 0
        max_prefix = values[0] + 0
        # First = value[i] + i
        # Second = values[j] - j
        max_score = 0
        for i in range(1, len(values)):
            element = values[i]
            second = element - i
            max_score = max(max_score, max_prefix + second)
            max_prefix = max(max_prefix, i + element)
        return max_score


if __name__ == '__main__':
    s = Solution()
    print(s.maxScoreSightseeingPair([8,1,5,2,6]))
