class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        b=set(brokenLetters);return sum(1 for w in text.split() if not set(w) & b)
