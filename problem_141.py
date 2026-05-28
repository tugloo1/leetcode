# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        step = 0
        while fast:
            if step % 2 == 0:
                fast = fast.next
            else:
                fast = fast.next
                slow = slow.next
            if fast == slow:
                return True
            step += 1

        return False
