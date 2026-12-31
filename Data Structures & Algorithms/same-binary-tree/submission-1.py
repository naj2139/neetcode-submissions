# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# BFS
# class Solution:
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
#         if not p and not q:
#             return True
#         queue = deque([[p,q]])
#         while queue:
#             pNode, qNode = queue.popleft()
#             if not pNode and not qNode:
#                 continue
#             elif (pNode and not qNode) or (qNode and not pNode):
#                 return False
#             elif pNode.val != qNode.val:
#                 return False
#             else:
#                 queue.append([pNode.left, qNode.left])
#                 queue.append([pNode.right, qNode.right])
#         return True


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        elif (p and not q) or (q and not p):
            return False
        elif p.val != q.val:
            return False
        else:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        





