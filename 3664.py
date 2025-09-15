from collections import defaultdict, Counter
class Solution:
    def score(self, cards: List[str], x: str) -> int:
        dups = Counter(cards)
        print(dups)

        left = 0
        right = 0
        both = 0

        for c in cards:
            if c[0] == c[1] == x:
                both += 1
            elif c[0] == x:
                left += 1
            elif c[1] == x:
                right += 1

        print(left, right, both)

        if both > 0:
            if right % 2 == 1 and left % 2 == 1:
                left += 1
                right += both - 1
            elif right % 2 == 1:
                right += both
            else:
                left += both

        return (left//2) + (right//2)
        
#ad ad ad ad ad ad ab ab ac ac ae
 
