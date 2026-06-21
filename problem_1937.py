from typing import List
from unittest import TestCase

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        max_score = 0
        memo = {}
        # for i in range(len(points[0])):
        #     max_score = max(max_score, self.dp_top_down(0, i, points, memo))
        # return max_score
        c2 = self.dp_bottom_up(points)
        return c2

    def dp_top_down(self, i, j, points, memo) -> int:
        t = (i, j)
        cols = len(points[0])
        if t in memo: return memo[t]
        if i == len(points) - 1:
            memo[t] = points[i][j]
            return memo[t]
        max_points = 0
        for k in range(0, cols):
            local_score = points[i][j] + self.dp_top_down(i + 1, k, points, memo) - abs(k -j )
            max_points = max(max_points, local_score)

        memo[t] = max_points
        return memo[t]

        # X(i, j) # The number of max points I can get if I was forced to choose (i, j) and ignoring everyhting avoe
        # Relation: for k from 0 : num of cols - 1
        # X(i, j) = max(X(i+1, k) * abs(k - j) for k: [0..num_of_cols - 1]
        # Base case: if i == len(points) - 1: return points[i][j]
    def get_running_prefix_max_array(self, array):
        last = float('-inf')
        prefix_max = []
        for j, score in enumerate(array):
            max_to_append = max(last, score + j)
            prefix_max.append(max_to_append)
            last = max_to_append
        return prefix_max

    @staticmethod
    def get_running_suffix_max_array(array):
        last = float('-inf')
        suffix_max = []
        items = list(enumerate(array))
        items.reverse()
        for j, score in items:
            max_to_append = max(last, score - j)
            suffix_max.append(max_to_append)
            last = max_to_append
        suffix_max.reverse()
        return suffix_max

    def dp_bottom_up(self, points):
        rows = len(points)
        cols = len(points[0])

        last_row = points[-1]
        prefix_sum = self.get_running_prefix_max_array(last_row) # O(cols)
        suffix_sum = self.get_running_suffix_max_array(last_row) # O(cols)
        for i in reversed(range(0, rows - 1)):
            score_array = []
            for k, score in enumerate(points[i]):
                max_array = []
                if k > 0:
                    max_array.append(score -k + prefix_sum[k - 1])
                max_array.append(score + last_row[k])
                if k < cols - 1:
                    max_array.append(score + k + suffix_sum[k + 1])
                score_array.append(max(max_array))

            # get the left max score
            # get the middle score
            # get the right max score
            # get the max of the 3 and add it to score_array

            # Setup for next row
            last_row = score_array
            prefix_sum = self.get_running_prefix_max_array(last_row)  # O(cols)
            suffix_sum = self.get_running_suffix_max_array(last_row)  # O(cols)

        return max(last_row)


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            # ([[1, 2, 3], [1, 5, 1], [3, 1, 1]], 9),
            # ([[1,5],[2,3],[4,2]], 11),
            ([
                 [0,3,0,4,2],
                 [5,4,2,4,1],
                 [5,0,0,5,1],
                 [2,0,1,0,3]], 15)
        ]

    def test_(self):
        for i, correct in self.cases:
            self.assertEqual(
                self.s.maxPoints(i),
                correct
            )
    def test_b(self):
        self.assertEqual(self.s.get_running_suffix_max_array([10, 0, 0]), [10, -1, -2])

