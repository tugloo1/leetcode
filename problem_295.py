import heapq
import unittest

class MaxHeap(object):
    def __init__(self):
        self.heap = []

    def add(self, num):
        heapq.heappush(self.heap, num * -1)

    def get_max(self):
        return self.heap[0] * -1

    def extract_max(self):
        return heapq.heappop(self.heap) * -1

    def __len__(self):
        return len(self.heap)


class MedianFinderTest(unittest.TestCase):
    def setUp(self) -> None:
        self.median_finder = MedianFinder()

    def test_one(self):
        for i in [2, 3, 4]:
            self.median_finder.addNum(i)
        self.assertEqual(self.median_finder.findMedian(), 3)

    def test_two(self):
        for i in [2, 3]:
            self.median_finder.addNum(i)
        self.assertEqual(self.median_finder.findMedian(), 2.5)

class MedianFinder(object):

    def __init__(self):
        self.heap_low, self.heap_high = MaxHeap(), []
        self.is_empty = True

    def addNum(self, num):
        """
        :type num: int
        :rtype: None
        """
        if self.is_empty:
            self.heap_low.add(num)
            self.is_empty = False
            return

        if num > self.heap_low.get_max():
            heapq.heappush(self.heap_high, num)
        else:
            self.heap_low.add(num)

        if len(self.heap_low) == len(self.heap_high) + 2:
            heapq.heappush(self.heap_high, self.heap_low.extract_max())
            return
        if len(self.heap_high) == len(self.heap_low) + 2:
            self.heap_low.add(heapq.heappop(self.heap_high))
            return

    def findMedian(self):
        """
        :rtype: float
        """
        if len(self.heap_low) == len(self.heap_high):
            return (self.heap_low.get_max() + self.heap_high[0]) / 2
        else:
            if len(self.heap_high) > len(self.heap_low):
                return self.heap_high[0]
            return self.heap_low.get_max()


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()