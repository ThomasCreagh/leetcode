from collections import Counter
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        count = Counter(s)
        start = 0
        current = Counter(s[:1])
        for end in range(1, len(s)+1):
            #print(count, current)
            if len(current) and current.items() <= count.items():
                res.append(end-start)
                start = end
                current = Counter(s[start:end+1])
            else:
                current[s[end]] += 1
                end += 1
        if end-start != 0:
            res.append(end-start)
        return res
