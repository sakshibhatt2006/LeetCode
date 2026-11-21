class Solution(object):
    def characterReplacement(self, s, k):
        n=len(s)
        length=0
        l=0
        freq=[0]*26
        for r in range(n):
            idx=ord(s[r])-ord('A')
            freq[idx]+=1
            replacements=(r-l+1)-max(freq)
            while replacements>k:
                freq[ord(s[l])-ord('A')]-=1
                l=l+1
                replacements=(r-l+1)-max(freq)
            length=max(length,r-l+1)
        return length


        """
        :type s: str
        :type k: int
        :rtype: int
        """
        