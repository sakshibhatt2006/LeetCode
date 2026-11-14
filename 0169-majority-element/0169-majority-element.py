class Solution(object):
    def majorityElement(self, nums):
       dict={}
       n=len(nums)
       for num in nums:
        if num in dict:
            dict[num]+=1
        else:
            dict[num]=1
        for k,v in dict.items():
            if v > n//2:
                return k

        """
        :type nums: List[int]
        :rtype: int
        """
        