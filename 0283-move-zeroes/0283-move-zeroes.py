class Solution(object):
    def moveZeroes(self, nums):
        res=[0]*len(nums)
        j=0
        for i in range(len(nums)):
            if nums[i]!=0:
                res[j]=nums[i]
                j=j+1
        nums[:]= res

        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        