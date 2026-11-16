class Solution(object):
    def sortedSquares(self, nums):
        n = len(nums)
        l = 0
        r = n - 1
        k = n - 1

        res = [0] * n

        while l <= r:
            if (nums[l]*nums[l]>nums[r]*nums[r]):
                res[k] = nums[l] * nums[l]
                l += 1
            else:
                res[k] = nums[r] * nums[r]
                r -= 1

            k -= 1

        return res
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
