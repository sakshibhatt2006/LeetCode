class Solution(object):
    def sortColors(self, nums):
        l=0
        r=len(nums)-1
        m=0
        while m<=r:
            if nums[m]==0:
                nums[m],nums[l]=nums[l],nums[m]
                l+=1
                m+=1

            elif nums[m] == 1:
                m += 1

            else:
                nums[m], nums[r] = nums[r], nums[m]
                r-=1
        
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        