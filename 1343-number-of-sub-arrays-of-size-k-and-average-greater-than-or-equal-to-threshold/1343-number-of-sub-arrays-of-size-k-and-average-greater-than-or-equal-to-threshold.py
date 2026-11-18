class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        summ=0
        count=0
        n=len(arr)
        for i in range(k):
            summ+=arr[i]
        if(summ//k)>=threshold:
            count+=1
        for i in range(k,n):
            summ+=arr[i]
            summ-=arr[i-k]
            if(summ//k)>=threshold:
                count+=1
        return count
                
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        