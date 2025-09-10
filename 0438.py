from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        p_c = Counter(p)
        res = []
        s_c = Counter(s[:len(p)])
        if s_c == p_c:
            res.append(0)
        for i in range(len(s)-len(p)):
            s_c[s[i]] -= 1
            s_c[s[i+len(p)]] += 1

            if s_c == p_c:
                res.append(i+1)
        return res
            

        
