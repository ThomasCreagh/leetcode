class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        u = []
        for i in nums:
            if i not in u:
                u.append(i)
                nums[len(u)-1] = i
        return len(u)
        
