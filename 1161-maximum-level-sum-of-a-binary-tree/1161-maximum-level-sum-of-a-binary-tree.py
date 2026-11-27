# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxLevelSum(self, root):
        q=deque()
        q.append(root)
        level=0
        maxi=float("-inf")
        ans=0
        while q:
            level+=1
            summ=0
            size=len(q)
            for _ in range(size):
                node=q.popleft()
                summ+=node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if summ>maxi:
                maxi=summ
                ans=level
        return ans



        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        