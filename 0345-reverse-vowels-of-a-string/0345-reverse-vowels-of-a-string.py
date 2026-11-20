class Solution(object):
    def reverseVowels(self, s):
        st="aeiouAEIOU"
        l=0
        r=len(s)-1
        s = list(s)
        while l<r:
            if l<r and s[l] not in st:
                l+=1
            elif l<r and s[r] not in st:
                r-=1
            else:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
        return "".join(s)
            
        """
        :type s: str
        :rtype: str
        """
        