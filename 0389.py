from collections import Counter

class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        s_d = Counter(s)
        t_d = Counter(t)

        for k in t_d.keys():
            print(k)
            if s_d[k] != t_d[k]:
                return k

        
