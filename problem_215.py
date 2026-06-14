from heapq import heappop, heappush
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []

        # LI: H contains min(i, k) largest elements seen so far. h[0] will always be smallest
        for i in nums:
            if len(h) < k:
                heappush(h, i)
            else:
                # Case 1: i == h[0] Do nothing
                # Case 2: i < h[0] Do nothing
                # case 3: i > h[0] Pop it and insert
                if i > h[0]:
                    heappop(h)
                    heappush(h, i)
        return h[0]



if __name__ == '__main__':
    s = Solution()
    print(s.findKthLargest([3,2,1,5,6,4], 2))