class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_str = ""
        for i in range(len(s)-1):
            for j in range(i+1, len(s)):
                if s[i:j+1] == s[i:j+1][::-1]:
                    max_str = s[i:j+1] if len(s[i:j+1]) > len(max_str) else max_str
        if max_str == "" and len(s) > 0:
            max_str = s[0]
        return max_str

        
