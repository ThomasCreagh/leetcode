class Solution(object):
    def removeElement(self, nums, val):
        n = nums.count(val)
        if val in nums:
            nums.sort() 
            s = nums.index(val)
            b = len(nums) - 1
            for i in range(s, n+s):
                nums[i] = nums[b]
                if i > b:
                    break
                b -= 1
            nums = nums[:-len(nums) - n]
        return len(nums) - n
