class Solution(object):
    def lengthOfLastWord(self, s):
        last_word=s.strip().split()[-1]
        return len(last_word)
        """
        :type s: str
        :rtype: int
        """
        