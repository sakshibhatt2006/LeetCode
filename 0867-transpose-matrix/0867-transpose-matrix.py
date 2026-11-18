class Solution(object):
    def transpose(self, matrix):
        n=len(matrix)
        m=len(matrix[0])
        tp=[[0]*n for i in range(m)]
        for i in range(n):
            for j in range(m):
                tp[j][i]=matrix[i][j]
        return tp

        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        