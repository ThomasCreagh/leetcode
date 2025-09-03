class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = nums[0]
        t = 0

        for n in nums:
            t = 0 if t < 0 else t
            t += n
            res = t if t > res else res
        
        return res
        
