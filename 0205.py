class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d = {}
        for i, j in zip(s, t):
            if i in d:
                if d[i] != j:
                    return False
            else:
                if j in d.values():
                    return False
                d[i] = j
        return True

        
