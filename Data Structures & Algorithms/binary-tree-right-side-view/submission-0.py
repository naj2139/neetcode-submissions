# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []
        
        queue = deque([root])
        path = []
        while queue:
            val = []
            for _ in range(len(queue)):
                node = queue.popleft()
                if len(queue) == 0:
                    path.append(node.val)
                if node.left:
                    val.append(node.left)
                if node.right:
                    val.append(node.right)
            for v in val:
                queue.append(v)
        return path