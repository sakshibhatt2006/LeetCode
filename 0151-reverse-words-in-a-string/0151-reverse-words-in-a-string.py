class Solution(object):
    def reverseWords(self, s):
        res=[]
        j=len(s)-1
        while j>=0:
            while j>=0 and s[j]==' ':
                j-=1
            if j<0:
                break
            i=j
            while i>=0 and s[i]!=' ':
                i-=1
            res.append(s[i+1:j+1])
            j = i

        return " ".join(res)
        """
        :type s: str
        :rtype: str
        """
        