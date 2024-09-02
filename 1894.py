class Solution(object):
    def chalkReplacer(self, chalk, k):
        k %= sum(chalk)
        for i, t in enumerate(chalk):
            k -= t
            if k < 0:
                return i

