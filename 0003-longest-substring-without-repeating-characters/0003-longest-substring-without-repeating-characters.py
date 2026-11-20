class Solution(object):
    def lengthOfLongestSubstring(self, s):
        unique_chars = set()
        n=len(s)
        l = 0
        maxi = 0

        for r in range(n):
            while s[r] in unique_chars:
                unique_chars.remove(s[l])
                l += 1

            unique_chars.add(s[r])

            maxi = max(maxi, r - l + 1)

        return maxi

        """
        :type s: str
        :rtype: int
        """
        