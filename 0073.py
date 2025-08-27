class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        cords = set()
        for y in range(len(matrix)):
            for x in range(len(matrix[0])):
                if matrix[y][x] == 0:
                    cords.update(
                        [(x, i) for i in range(len(matrix))] +
                        [(i, y) for i in range(len(matrix[0]))]
                    )

        for c in cords:
            matrix[c[1]][c[0]] = 0

        
