class Solution(object):
    def maxVowels(self, s, k):
        st="aeiou"
        n=len(s)
        maxi=0
        count=0
        for i in range(k):
            if s[i] in st:
                count+=1
        maxi=max(maxi,count)
        for i in range (k,n):
            if s[i] in st:
                count+=1
            if s[i-k] in st:
                count-=1

            maxi = max(maxi, count)

        return maxi

        """
        :type s: str
        :type k: int
        :rtype: int
        """
        