class Solution(object):
    def diagonalSum(self, mat):
        n=len(mat)
        summ=0
        for i in range(n):
            summ+=mat[i][i]
            summ+=mat[i][n-i-1]
        if n%2==1:
              summ -= mat[n//2][n//2]

        return summ

        """
        :type mat: List[List[int]]
        :rtype: int
        """
        