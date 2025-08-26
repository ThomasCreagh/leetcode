class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        # a**2 = b**2 + c**2
        longest = list(sorted(
            [((i[0]**2 + i[1]**2)**(1/2), i) for i in dimensions],
            key=lambda x: x[0]
        ))
        max_len = list(filter(lambda x: x[0] == longest[-1][0], longest))
        max_area = max([(i[1][0] * i[1][1], i[1]) for i in max_len], key=lambda x: x[0])[0]
        return max_area
            
        
