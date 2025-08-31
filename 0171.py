class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """
        out = 0
        for i, v in enumerate(columnTitle):
            out += (ord(v) - ord("A") + 1) * (26 ** (len(columnTitle) - i - 1))
             
        return out
        
