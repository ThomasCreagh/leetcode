class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        size = len(matrix[0])
        for r in range(size//2):
            for x in range(size-1-(r*2)):
                matrix[r][r+x], matrix[r+x][size-1-r] = matrix[r+x][size-1-r], matrix[r][r+x]
                matrix[r][r+x], matrix[size-1-r][size-1-x-r] = matrix[size-1-r][size-1-x-r], matrix[r][x+r]
                matrix[r][x+r], matrix[size-1-x-r][r] = matrix[size-1-x-r][r], matrix[r][x+r]

