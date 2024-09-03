class Solution(object):
    def getLucky(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        a = ord('a') - 1
        n = ""
        for i, t in enumerate(s):
            n += str(int(ord(t) - a))
        
        for i in range(k):
            n = str(sum(map(int, n)))

        return int(n)

        
