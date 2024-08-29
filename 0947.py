class Solution(object):
    def removeStones(self, stones):
        """
        :type stones: List[List[int]]
        :rtype: int
        """
        o_len = len(stones)
        t = []
        c = []
        for i in stones:
            t.append(i)
            while True:
                for j in t:
                    for k in stones:
                        if k[0] == j[0] or k[1] == j[1]:
                            c.append(k)
                            stones.remove(k)
                if len(c) == 0:
                    break
                t = c
                c = []
            t = []
            stones.insert(0, i)

        return o_len - len(stones)
