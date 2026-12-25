class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ctr = Counter(s)

        for c in t:
            if c not in ctr: return False 
            ctr[c] -= 1
            if ctr[c] == 0: del ctr[c]
        return not ctr 