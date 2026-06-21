from unittest import TestCase
import bisect
from typing import List

# You are given an array of non-overlapping intervals intervals where intervals[i] = [starti, endi] represent the start and the end of the ith interval and intervals is sorted in ascending order by starti.
# You are also given an interval newInterval = [start, end] that represents the start and end of another interval.
#
# Insert newInterval into intervals such that intervals is still sorted in ascending order by starti and intervals still does not have any overlapping intervals (merge overlapping intervals if necessary).
#
# Return intervals after the insertion.
#
# Note that you don't need to modify intervals in-place. You can make a new array and return it.



class Solution:

    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        return self.insert_b(intervals, newInterval)

    def insert_l(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        head, tail = [], []
        for interval in intervals:
            new_start, new_end = newInterval[0], newInterval[1]
            i_start, i_end = interval[0], interval[1]
            if new_start > i_end:
                head.append(interval)
            elif i_start > new_end:
                tail.append(interval)
            else:
                newInterval = [
                    min(i_start, new_start),
                    max(i_end, new_end)
                ]
        return head + [newInterval] + tail

    def insert_b(self, intervals: List[list[int]], newInterval: List[int]) -> List[List[int]]:
        # intervals: [[1, 3], [6, 9]], new interval: [2, 5]
        new_start, new_end = newInterval[0], newInterval[1] # 2, 5
        interval_x = bisect.bisect_left(intervals, new_start, key=lambda x: x[1]) # 0
        interval_y = bisect.bisect_left(intervals, new_end, key=lambda x: x[0]) # 1
        output = []
        head = interval_x - 1
        tail = interval_y + 1
        if head >= 0:
            output = intervals[:interval_x]
        new_start = min(new_start, intervals[interval_x][0])
        new_end = max(new_end, intervals[interval_y][1])
        output.append([new_start, new_end])

        if tail < len(intervals):
            output += intervals[interval_y:]
        # Case1: There exists an interval x with the x_end == new_start
                # case1a: There exists an interval y start == new_end
                      # Merge [IntervalX..IntervalY]
                # case1b: There does not exist interval y_start == new_end
                   # Merge [IntervalX..interval)

        # Case2: There does not exist an interval x with x_end == new_start
            # Case 2a: There exists an interval y, where y_start == new_end
                # Merge     (intervalX..intervalY]

            # Case 2b: There does not exist an interval y, where y_start == new_end
                # Merge     (intervalX..intervalY)
        return output






class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
            # ([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8], [[1,2],[3,10],[12,16]]),
            # ([[1,5]], [2,3], [[1,5]]),
            # ([], [5, 7], [[5,7]]),
            # ([[1,5]], [6, 8], [[1,5], [6,8]])
            ]

    def test_insert(self):
        for main, new, correct in self.cases:
            self.assertEqual(
                self.s.insert(main, new),
                correct
            )





