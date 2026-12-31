# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = [k, None]
        path = []
        def helper(node):
            if not node:
                return
            helper(node.left)
            count[0] -= 1
            if not count[0]:
                count[1] = node.val
            helper(node.right)
        helper(root)
        return count[1]