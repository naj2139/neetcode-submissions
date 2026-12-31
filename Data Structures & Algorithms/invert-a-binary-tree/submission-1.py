# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if not root:
            return TreeNode('', None, None)

        res = TreeNode(root.val)
        stack = [[root, res]]

        while(stack):
            node,resNode = stack.pop()
            

            if node.left:
                resNode.right = TreeNode(node.left.val)
                stack.append([node.left, resNode.right])

            if node.right:
                resNode.left = TreeNode(node.right.val)
                stack.append([node.right, resNode.left])

        return res

