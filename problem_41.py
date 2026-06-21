from typing import List

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Assume intervals is sorted by start_time (Interval[0])  -> Big oh(n log n)
        # Property, if you need x meetings, at some point that means there x - 1 meetings with start time that
        # before another meeting and after that another meeting

        # Approach 1, for each time slot, mark how many rooms are using it in a hash and then return max
        # Problem. Interval time can vary from 0 to 1 million so something like [0 100,000] can be problematic

        # Approach 2:
        # [0, 5] [4, 10] [9, 11]
        # Envelope interval when the next one collides

        # Approach 3
        # DP(i): The number of meeting rooms needed for ith interval onwards [i, end]

        # Two pointer approach (Approach 4)
        # Let anchor_meeting be the ith meeting in two pointer approach
        # Let frontier_meeting be the j+1th meeting in two pointer approach
        # Case 1: The start time of next meeting is before anchor meeting
        # Increment frontier meeting and max
        # Case 2: The start time of next meeting is after last meeting -> Increment anchor meeting
        anchor, frontier = 0, 1
        min_meeting_rooms = 1
        # Loop invariant: Frontier represents the meeting room we have to compare with the anchor
        while frontier < len(intervals):
            if anchor == frontier:
                frontier += 1
                continue
            anchor_interval = intervals[anchor]
            frontier_interval = intervals[frontier]
            if frontier_interval.start > anchor_interval.end:
                anchor += 1
            else:
                frontier += 1
                min_meeting_rooms = max(min_meeting_rooms, frontier - anchor)

        return min_meeting_rooms





if __name__ == '__main__':
    s = Solution()
    cases = [
        ([(0, 40), (5, 10), (15, 20)], 2),
        # ([(0,100)], 1)
    ]
    for intervals, correct in cases:
        intervals = [Interval(interval[0], interval[1]) for interval in intervals]
        print(s.minMeetingRooms(intervals))
        print("Correct " +  str(correct))
