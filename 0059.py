class Solution(object):
    def generateMatrix(self, n):
        """
        :type n: int
        :rtype: List[List[int]]
        """
        matrix = [[0 for _ in range(n)] for _ in range(n)]
        x = -1
        y = 0
        c = 1
        for r in range((n//2)+1):
            w = n-(r*2)
            for i in range(4 if w > 1 else 1):
                if i == 0:
                    v = w 
                elif i == 3:
                    v = w-2
                else:
                    v = w-1
                for j in range(v):
                    if i == 0:
                        x += 1
                    elif i == 1:
                        y += 1
                    elif i == 2:
                        x -= 1
                    elif i == 3:
                        y -= 1
                    matrix[y][x] = c
                    c += 1
        return matrix
                    
