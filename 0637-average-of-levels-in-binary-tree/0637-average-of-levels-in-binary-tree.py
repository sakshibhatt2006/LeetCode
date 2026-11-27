# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def averageOfLevels(self, root):
        q=deque()
        q.append(root)
        res=[]
        while q:
            size=len(q)
            summ=0
            for _ in range(size):
                node=q.popleft()
                summ+=node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(float(summ)/size)
        return res

        """
        :type root: Optional[TreeNode]
        :rtype: List[float]
        """
        