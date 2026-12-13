# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def addOneRow(self, root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
        if depth == 1:
            return TreeNode(val, root, None)

        q = deque([(root, 1)])

        while q:
            node, d = q.popleft()

            if d == depth - 1:
                new_left = TreeNode(val)
                new_left.left = node.left
                node.left = new_left

                new_right = TreeNode(val)
                new_right.right = node.right
                node.right = new_right
            else:
                if node.left:
                    q.append((node.left, d + 1))
                if node.right:
                    q.append((node.right, d + 1))

        return root