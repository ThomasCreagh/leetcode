class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        index = len(nums) // 2
        dif = max(index // 2, 1)
        while (nums[index] != target):
            if target < nums[index]:
                if target > nums[index-1]:
                    break
                index = max(index - dif, 0)
            else:
                index = min(index + dif, len(nums))
            if index >= len(nums) or index <= 0:
                break
            dif = max(dif // 2, 1)
        return index
        
