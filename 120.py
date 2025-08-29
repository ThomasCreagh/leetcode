class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        for i in range(1, len(triangle)):
            l = triangle[i-1]
            n = triangle[i]
            triangle[i] = (
                [l[0] + n[0]] +
                [min(l[j-1], l[j]) + n[j] for j in range(1, len(l))] +
                [l[-1] + n[-1]]
            )
        return min(triangle[-1])

        
