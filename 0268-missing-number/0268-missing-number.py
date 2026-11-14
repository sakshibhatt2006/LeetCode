class Solution(object):
    def missingNumber(self, nums):
        sum1=0
        sum2=0
        n=len(nums)
        for i in range(0,n+1):
            sum1+=i
        for i in range(0,n):
            sum2+=nums[i]
        return sum1-sum2
        """
        :type nums: List[int]
        :rtype: int
        """
        