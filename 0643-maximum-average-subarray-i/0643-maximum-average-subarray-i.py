class Solution(object):
    def findMaxAverage(self, nums, k):
        n = len(nums)
        summ = 0
        maxi = float('-inf')

        # Calculate the first window sum
        for i in range(k):
            summ += nums[i]

        maxi = summ

        # Slide the window
        for i in range(k, n):
            summ += nums[i]
            summ -= nums[i-k]

            maxi = max(maxi, summ)

        return float(maxi) / k


        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        