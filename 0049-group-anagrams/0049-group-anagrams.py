from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dictionary=defaultdict(list)
        for word in strs:
            seq="".join(sorted(word))
            dictionary[seq].append(word)
        return list(dictionary.values())