class Solution(object):
    def maximumWealth(self, accounts):
        n=len(accounts)
        maxi=0
        for i in range(n):
            sum1=0
            sum1=sum(accounts[i])
            maxi=max(sum1,maxi)
        return maxi
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        