# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        power = 1
        v1 = v2 = 0

        while l1 or l2:
            if l1:
                v1 += l1.val * power
                l1 = l1.next
            
            if l2:
                v2 += l2.val * power 
                l2 = l2.next  
            
            power *= 10

        num = v1 + v2
        head = ListNode()
        tmp = head

        if num == 0: return ListNode(0)

        while num > 0:
            d = num % 10     
            tmp.next = ListNode(d)   
            num = num // 10
            tmp = tmp.next

        return head.next
        
        