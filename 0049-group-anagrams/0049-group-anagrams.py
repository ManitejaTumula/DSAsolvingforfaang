from collections import Counter
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res=collections.defaultdict(list)
        for ch in strs:
            count=[0] * 26
            for c in ch:
                count[ord(c)-ord("a")]+=1
            res[tuple(count)].append(ch)
        return list(res.values())


        