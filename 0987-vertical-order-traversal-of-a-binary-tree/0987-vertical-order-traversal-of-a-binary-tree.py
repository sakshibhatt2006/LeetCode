# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def verticalTraversal(self, root):
        if not root:
            return []
        nodes = []
        queue = [(root, 0, 0)]

        while queue:
            node, row, col = queue.pop(0)

            nodes.append((col, row, node.val))

            if node.left:
                queue.append((node.left, row + 1, col - 1))

            if node.right:
                queue.append((node.right, row + 1, col + 1))

        nodes.sort()

        result = []
        prev_col = None

        for col, row, val in nodes:
            if col != prev_col:
                result.append([])

            result[-1].append(val)
            prev_col = col

        return result














        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        