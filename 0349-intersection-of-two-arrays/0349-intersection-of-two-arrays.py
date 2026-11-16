class Solution(object):
    def intersection(self, nums1, nums2):
        dict={}
        res=[]
        for num in nums1:
            dict[num]=1
        for num in nums2:
            if num in dict:
                res.append(num)
                del dict[num]
        return res
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        