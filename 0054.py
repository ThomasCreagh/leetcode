class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        output = list()
        wid = len(matrix[0])
        lth = len(matrix)
        for r in range(-(-min(lth, wid)//2)):
            print("reset")
            cords = {"x": r, "y": r}
            #output.append(matrix[cords["y"]][cords["x"]])
            #print(cords["x"], cords["y"])
            #if wid == 1:
            #    return [i[0] for i in matrix]
            #elif lth == 1:
            #    return matrix[0]
            #elif wid-(r*2) <= 1:
            #    cords["y"] += 1
            #else:
            #    cords["x"] += 1
            for m in range(2*(lth-(r*2)) + 2*(wid-(r*2)) - 4):
                print(cords["x"], cords["y"])
                output.append(matrix[cords["y"]][cords["x"]])
                if cords["y"] == r and cords["x"] != wid-r-1:
                    cords["x"] += 1
                elif cords["x"] == r and cords["y"] != r:
                    cords["y"] -= 1
                elif cords["y"] == lth-r-1 and cords["x"] != r:
                    cords["x"] -= 1
                elif cords["x"] == wid-r-1 and cords["y"] != lth-r-1:
                    cords["y"] += 1
            
        return output
            
            
