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
            tmp = head.next  # ptr -> 1, 2
            head.next = prev # head.next -> None, 0
            prev = head      # prev -> 0, 1, 2, 3, 
            head = tmp       # head -> 1, 2
        return prev
        