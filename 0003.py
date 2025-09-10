class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = int(bool(s))
        i = 0
        j = 2
        while i < len(s) - 1:
            if j-i == len(set(s[i:j])):
                res = res if res > j-i else j-i
                j += 1
            else:
                i += 1
                j = i + 2
        return res
            

        
