class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
        
        consts = []
        vowel_lst = []
        previous_i = 0
        for i, c in enumerate(s):
            if c in vowels:
                consts.append(s[previous_i:i])
                vowel_lst.append(c)
                previous_i = i+1
                
        if s[previous_i:] in vowels:
            vowel_lst.append(s[previous_i:])
        else:
            consts.append(s[previous_i:])
        print(consts, vowel_lst) 
        for i, c in enumerate(reversed(vowel_lst)):
            consts.insert((i*2)+1, c)
        
        return ''.join(consts)
                
            
            
        
