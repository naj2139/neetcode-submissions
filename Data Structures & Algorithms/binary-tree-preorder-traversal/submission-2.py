# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        stack = []
        def helper(node):
            if not node:
                return []
            stack.append(node.val)
            helper(node.left)
            helper(node.right)
            return stack
        return helper(root)