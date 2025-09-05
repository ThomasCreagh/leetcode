class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        dp = [[1]]
        for _ in range(1, numRows):
            dp.append(
                [1] +
                [dp[-1][i] + dp[-1][i+1] for i in range(len(dp[-1]) - 1)] +
                [1]
            )
        return dp
