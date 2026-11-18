class Solution(object):
    def countNegatives(self, grid):
        count = 0
        n = len(grid[0])

        for row in grid:
            l = 0
            r = n - 1

            while l <= r:
                mid = (l + r) // 2

                if row[mid] < 0:
                    r = mid - 1
                else:
                    l = mid + 1

            count += n - l

        return count
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        