class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hashmap => key = sorted string ctr, key = array of anagrams 
        hm = defaultdict(list)
        for w in strs:
            key = "".join(sorted(w))
            hm[key].append(w)
        return list(hm.values())
        