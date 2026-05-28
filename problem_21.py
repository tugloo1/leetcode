# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(100, None)
        last = head
        while list1 and list2:
            if list1.val < list2.val:
                to_add = list1
                list1 = list1.next
                to_add.next = None
                last.next = to_add
                last = to_add
            else:
                to_add = list2
                list2 = list2.next
                to_add.next = None
                last.next = to_add
                last = to_add
        if list1:
            last.next = list1
        if list2:
            last.next = list2

        return head.next
        # Cases
        # Both list1 and list2 are defined
        # Case1 list1 < list2
        # Case2 list1 > list2
        # case3 list1 == list2
        # Neither list1 and list2 are defined
        # Only one is defined
        #   Only list1 is defined
        #   Only List2 is defined
