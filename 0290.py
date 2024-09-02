class Solution(object):
    def wordPattern(self, pattern, s):
        return len(set(zip(s.split(" "),pattern)))==len(set(s.split(" ")))==len(set(pattern)) and len(s.split(" ")) == len(pattern)
