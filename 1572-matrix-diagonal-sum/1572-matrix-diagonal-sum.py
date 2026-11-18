class Solution(object):
    def diagonalSum(self, mat):
        n=len(mat)
        summ=0
        for i in range(n):
            for j in range(n):
                if(i==j or i+j==n-1):
                    summ+=mat[i][j]
        return summ
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        