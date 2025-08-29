from collections import Counter

class Solution:
    def longestPalindrome(self, s: str) -> int:
        c = Counter(s)
        add_one = 0
        count = 0
        for v in c.values():
            if v % 2 == 0:
                count += v
            else:
                add_one = 1
                count += v - 1
        count += add_one
        return count
        
