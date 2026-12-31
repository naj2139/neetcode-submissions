# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(node, high=float('inf'), low=float('-inf')):
            if not node:
                return True
            
            if not (low < node.val < high):
                return False

            left = helper(node.left, node.val, low)
            right = helper(node.right, high, node.val)
            return left and right

        return helper(root)