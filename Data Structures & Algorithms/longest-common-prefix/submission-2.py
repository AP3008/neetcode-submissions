class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # strs is never empty 
        # At max the smallest prefix will be the shortest string in strs.
        # at min it is the empty string. 
        res = strs[0]

        if len(strs) == 1: return res

        for i in range(1, len(strs)):
            if len(res) > len(strs[i]):
                res = res[:len(strs[i])]
            for j in range(len(res)):
                if res[j] != strs[i][j]:
                    res = res[:j]
                    break 
        return res