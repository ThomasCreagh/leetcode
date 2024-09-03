class Solution(object):
    def isHappy(self, n):
        o = n
        s = []
        while True:
            o = sum(map(lambda x: int(x)**2, str(o)))
            if o == 1:
                return True 
            elif o in s:
                return False
            s.append(o)
        
