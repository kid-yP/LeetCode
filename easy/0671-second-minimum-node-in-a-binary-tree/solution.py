# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        first = root.val
        second = float('inf')

        def dfs(node: TreeNode | None) -> None:
            nonlocal second
            if not node:
                return
            if first < node.val < second:
                second = node.val
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return -1 if second == float('inf') else int(second)