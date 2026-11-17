class Solution(object):
    def maxProfit(self, prices):
        n=len(prices)
        profit=0
        mp=prices[0]
        for i in range(1,n):
            if prices[i]<mp:
                mp=prices[i]
            else:
                profit=max(profit,prices[i]-mp)
        return profit

        """
        :type prices: List[int]
        :rtype: int
        """
        