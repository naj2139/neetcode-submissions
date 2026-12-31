# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        tmp = dummy
        while head:
            if head.val == val:
                tmp.next = head.next # previous.next = curr.next
            else:
                tmp = head # Don't want the node to go back if we remove 
            head = head.next
        return dummy.next