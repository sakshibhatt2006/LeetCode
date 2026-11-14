class Solution(object):
    def twoSum(self, nums, target):
        dict = {}
        n = len(nums)

        for i in range(n):
            req = target - nums[i]

            if req in dict:
                return [dict[req], i]

            dict[nums[i]] = i