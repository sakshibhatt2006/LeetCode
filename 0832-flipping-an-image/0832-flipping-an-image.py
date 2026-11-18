class Solution(object):
    def flipAndInvertImage(self, image):
        n = len(image[0])

        for i in range(len(image)):
            l = 0
            r = n - 1

            while l <= r:
                invert_l = 1 - image[i][l]
                invert_r = 1 - image[i][r]

                image[i][l] = invert_r
                image[i][r] = invert_l

                l += 1
                r -= 1

        return image
        """
        :type image: List[List[int]]
        :rtype: List[List[int]]
        """
        