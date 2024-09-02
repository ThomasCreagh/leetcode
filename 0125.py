class Solution(object):
    def isPalindrome(self, s):
        s = str(filter(lambda x: x.isalnum(), s.lower()))
        a = len(s) % 2 == 1
        return s[:len(s)//2] == s[len(s)//2+int(a):][::-1]
        
