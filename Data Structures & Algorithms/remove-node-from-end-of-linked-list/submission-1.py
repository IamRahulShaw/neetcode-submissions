# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sz = 0
        curr = head
        while curr != None:
            curr = curr.next
            sz += 1
        if sz==1:
            return None
        if sz==n:
            return head.next
        count = 1
        prev_remove = head
        while count < sz-n:
            prev_remove = prev_remove.next
            count += 1
        prev_remove.next = prev_remove.next.next
        return head