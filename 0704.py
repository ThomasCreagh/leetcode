class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        i = len(nums) // 2
        l_i = i
        while True:
            print(i)
            if nums[i] == target:
                return i
            elif nums[i] <= target:
                i += i//2
            elif nums[i] > target:
                i -= (i//2) + 1
            if i == l_i:
                return -1
            l_i = i
            


        
