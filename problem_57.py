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






class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
            ([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8], [[1,2],[3,10],[12,16]]),
            ([[1,5]], [2,3], [[1,5]]),
            ([], [5, 7], [[5,7]]),
            ([[1,5]], [6, 8], [[1,5], [6,8]])
            ]

    def test_insert(self):
        for main, new, correct in self.cases:
            self.assertEqual(
                self.s.insert(main, new),
                correct
            )





