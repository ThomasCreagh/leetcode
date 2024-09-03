class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """
        ranges = []
        for n in nums:
            if not ranges or n > ranges[-1][-1] + 1:
                ranges += [[]]
            ranges[-1][1:] = [n]
        return ['->'.join(map(str, r)) for r in ranges] 
        # if nums == []:
        #     return []
        # elif len(nums) == 1:
        #     return [str(nums[0])]
        # o_list = []
        # l_num = nums[0]
        # s_num  = nums[0]
        # for i, t in enumerate(nums[1:]):
        #     if t - l_num != 1:
        #         if nums[i] == s_num:
        #             o_list.append(str(s_num))
        #         else:
        #             o_list.append(str(s_num)+"->"+str(nums[i]))
        #         s_num = t
        #     if i == len(nums) - 2:
        #         if t == s_num:
        #             o_list.append(str(s_num))
        #         else:
        #             o_list.append(str(s_num)+"->"+str(t))
        #     print(o_list, t, l_num, s_num, t - l_num)
        #     l_num = t
        # return o_list

        
