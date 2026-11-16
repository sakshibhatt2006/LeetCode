class Solution(object):
    def runningSum(self, nums):
        n=len(nums)
        res=[0]*n
        for i in range(n):
            sum=0
            for j in range(i+1):
                sum+=nums[j]
            res[i]=sum
        return res
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        