class Solution(object):
    def isPalindrome(self, s):
        new_str=""

        for ch in s:
            if ch.isalnum():
                new_str+=ch.lower()

        if new_str==new_str[::-1]:
            return True
        else:
            return False
        """
        :type s: str
        :rtype: bool
        """
        