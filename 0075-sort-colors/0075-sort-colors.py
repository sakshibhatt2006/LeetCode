class Solution(object):
    def sortColors(self, nums):
        zeros = 0
        ones = 0
        twos = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
            if nums[i] == 1:
                ones += 1
            if nums[i] == 2:
                twos += 1

        for j in range(0, zeros):
            nums[j] = 0
        for j in range(zeros,zeros+ones):
            nums[j]=1
        for j in range(zeros,zeros+ones+twos):
            nums[j]=2
             
        

        for j in range(zeros, zeros + ones):
            nums[j] = 1

        for j in range(zeros + ones, zeros + ones + twos):
            nums[j] = 2


        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        