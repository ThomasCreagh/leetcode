class Solution:
    def romanToInt(self, s: str) -> int:
        sum_t = 0
        symbols = {
            "CM" : 900,
            "M" : 1000,
            "CD" : 400,
            "D" : 500,
            "XC" : 90,
            "C" : 100,
            "XL" : 40,
            "L" : 50,
            "IX" : 9,
            "X" : 10,
            "IV": 4,
            "V" : 5,
            "I" : 1,
        }
        for key in symbols.keys():
            print(s, sum_t)
            sum_t += s.count(key) * symbols[key]
            s = s.replace(key, "")
        return sum_t

        
