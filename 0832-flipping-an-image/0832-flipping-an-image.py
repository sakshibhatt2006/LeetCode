class Solution(object):
    def flipAndInvertImage(self, image):
        n=len(image)
        for i in range(n):
            image[i].reverse()
        for i in range(n):
            for j in range(n):
                if image[i][j]==0:
                    image[i][j]=1
                else:
                    image[i][j]=0
        return image

                    
        """
        :type image: List[List[int]]
        :rtype: List[List[int]]
        """
        