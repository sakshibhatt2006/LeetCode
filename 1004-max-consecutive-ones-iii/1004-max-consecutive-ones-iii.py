class Solution(object):
    def longestOnes(self, nums, k):
        l = 0
        zeros = 0
        max_length = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                zeros += 1

            while zeros > k:
                if nums[l] == 0:
                    zeros -= 1
                l += 1

            max_length = max(max_length, r - l + 1)

        return max_length

        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        