from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_c = Counter(t)
        s_c = Counter()

        start = 0
        end = 0
        res = s
        solution_found = False
        while end < len(s) or start < len(s) - len(t):
            #print(t_c, s_c, s[start:end])
            if t_c[s[start]] == 0:
                if end == start:
                    end += 1
                start += 1
            elif t_c <= s_c:
                if len(res) >= end-start:
                    res = s[start:end]
                    solution_found = True
                s_c[s[start]] -= 1
                start += 1
            else:
                if end < len(s):
                    if t_c[s[end]] > 0:
                        s_c[s[end]] += 1
                    end += 1
                else:
                    s_c[s[start]] -= 1
                    start += 1

        #print(t_c, s_c)
        if t_c == s_c:
            if len(res) >= end-start:
                res = s[start:end]
                solution_found = True

        return res if solution_found else ""



        
