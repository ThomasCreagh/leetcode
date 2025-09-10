class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        len_nums = len(nums)
        i = 0
        while i < len_nums:
            if nums[i] > 0 and nums[i] <= len_nums and nums[nums[i]-1] != nums[i]:
                temp = nums[i]
                nums[i] = nums[nums[i]-1]
                nums[temp-1] = temp
            else:
                i += 1

        for i in range(len_nums):
            if nums[i] != i+1:
                return i+1

        return len_nums + 1
