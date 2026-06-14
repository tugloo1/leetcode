from typing import List, Optional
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

def make_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    cur = head
    for val in arr[1:]:
        cur.next = ListNode(val)
        cur = cur.next
    return head



class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        if not cur.next:
            return cur
        next1 = head.next

        cur.next = None
        # Loop invariant: cur represents something that has already has its next either nulled or pointed in the right
        # direction
        while next1 != None:
            temp_next = next1.next
            next1.next = cur
            cur = next1
            next1 = temp_next

        return cur




if __name__ == '__main__':
    node = make_list([1,2,3,4,5])
    Solution().reverseList(node)
