class Solution:
    def reverseBits(self, n: int) -> int:
        return int((("0"*(34-len(bin(n))))+bin(n)[2:])[::-1],2)
