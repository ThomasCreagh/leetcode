class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, v in enumerate(nums):
            d.setdefault(target-v, []).append(i)

        for k, v in d.items():
            if d.get(target-k):
                for j in v:
                    if j != d[target-k][0]:
                        return [j, d[target-k][0]]
        
