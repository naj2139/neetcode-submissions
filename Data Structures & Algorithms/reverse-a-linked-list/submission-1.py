# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# None -> 0 -> 1 -> 2 -> 3 -> None
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            tmp = head.next   # tmp -> node-1
            head.next = prev  # head -> None
            prev = head       # prev -> None to node-0
            head = tmp        # head -> node-1
        return prev
        