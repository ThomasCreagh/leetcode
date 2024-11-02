class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        if len(strs) > 1:
            for i in range(min(len(strs[0]), len(strs[1]))):
                if strs[0][i] == strs[1][i]:
                    prefix += strs[0][i]
                else:
                    break
            for i in range(2, len(strs)):
                while prefix != strs[i][:len(prefix)]:
                    prefix = prefix[:-1]
        else:
            return strs[0] 
        return prefix

        
