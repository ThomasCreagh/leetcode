class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        a = []
        for i in s:
            if i in "({[":
                a.append(i)
            elif a and (i == chr(ord(a[-1]) + 1) or i == chr(ord(a[-1]) + 2)):
                a.pop()
            else:
                return False
        return not a
        
