from operator import itemgetter
class Solution(object):
    def majorityElement(self, nums):
        return max([(i, nums.count(i)) for i in set(nums)], key=itemgetter(1))[0]
        
