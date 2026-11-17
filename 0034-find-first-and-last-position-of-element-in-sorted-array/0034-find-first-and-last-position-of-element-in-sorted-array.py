class Solution(object):
    def searchRange(self, nums, target):
        def binarySearch(leftBias):
            l = 0
            r = len(nums) - 1
            ans = -1

            while l <= r:
                m = (l + r) // 2

                if nums[m] == target:
                    ans = m

                    if leftBias:
                        r = m - 1
                    else:
                        l = m + 1

                elif nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1

            return ans

        first = binarySearch(True)
        last = binarySearch(False)

        return [first, last]