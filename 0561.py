class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        sorted_n = sorted(nums)
        res = 0
        for i in range(0, len(nums), 2):
            res += sorted_n[i]
        return res
            
            
        
