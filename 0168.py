class Solution(object):
    def convertToTitle(self, columnNumber):
        """
        :type columnNumber: int
        :rtype: str
        """
        out  = ""
        while columnNumber > 0:
            columnNumber -= 1
            out = chr((columnNumber % 26) + ord("A")) + out
            columnNumber //= 26
        return out

            

        return chr(columnNumber + ord('A') - 1)
        
