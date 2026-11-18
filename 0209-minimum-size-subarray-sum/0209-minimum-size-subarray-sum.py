class Solution(object):
    def minSubArrayLen(self, target, nums):
        l=0
        n = len(nums)
        min_length = float('inf')
        summ=0
        for r in range(n):
            summ+=nums[r]
            while summ>=target:
                min_length=min(min_length,r-l+1)
                summ-=nums[l]
                l=l+1
            
        if min_length == float('inf'):
            return 0

        return min_length
                
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        