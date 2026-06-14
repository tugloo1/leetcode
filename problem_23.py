from typing import List, Optional
from heapq import heappush, heappop
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        result = []
        cur = self
        while cur:
            result.append(str(cur.val))
            cur = cur.next
        return "[" + " -> ".join(result) + "]"


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Strategy: Brute force, just take the min of each node
        if lists == []:
            return None
        counter = 0
        head = ListNode(100, None)
        last = head
        array = [l for l in lists if l]
        k = len(array)
        h = []
        # initialization
        for i in array:
            heappush(h, (i.val, counter, i))
            counter += 1

        # Loop invariant: unprocessed_node has not been attached yet
        # Loop invariant: k represents the number of lists for which we have not reached the end
        _, _, unprocessed_node = heappop(h)
        print(h)
        while unprocessed_node and k > 0:
            last.next = unprocessed_node
            last = last.next
            child = unprocessed_node.next
            if child == None:
                k -= 1
            else:
                heappush(h, (child.val, counter, child))
                # print(h)
                counter += 1
            if h:
                _, _, unprocessed_node = heappop(h)
        return head.next
def make_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    cur = head
    for val in arr[1:]:
        cur.next = ListNode(val)
        cur = cur.next
    return head

# Usage
lists = [make_list(a) for a in [[1,4,5],[1,3,4],[2,6]]]

if __name__ == '__main__':
    s = Solution()
    s.mergeKLists(lists)