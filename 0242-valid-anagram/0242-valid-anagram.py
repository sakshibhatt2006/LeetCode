class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        dict={}

        for ch in s:
            if ch in dict:
                dict[ch]+=1
            else:
                dict[ch]=1

        for ch in t:
            if ch not in dict:
                return False

            dict[ch]-=1

        for v in dict.values():
            if v>0:
                return False

        return True
            

        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        