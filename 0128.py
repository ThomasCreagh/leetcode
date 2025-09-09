class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s = set(nums)
        max_seq = 0
        for i in s:
            if i-1 not in s:
                count = 1
                while i+count in s:
                    count += 1
                max_seq = count if count > max_seq else max_seq
        return max_seq
