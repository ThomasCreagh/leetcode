class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        #max_n = max(nums)
        set_n = set(nums)
        res = []
        for i in range(1, len(nums)+1):
            if i not in set_n:
                res.append(i)
        return res
        
