from collections import Counter
class Solution:
    def equalFrequency(self, word: str) -> bool:
        d = Counter(word)
        
        max_freq = max(d.values())
        min_freq = min(d.values())
        sum_freq = len(word)
        len_freq = len(d.values())

        print(max_freq, min_freq, sum_freq, len_freq)

        if min_freq == 1 and (sum_freq-1)/(len_freq-1) == max_freq:
            return True
        elif (sum_freq-1)/(len_freq) == min_freq:
            return True
        elif len_freq == 1:
            return True
        else:
            return False
        
