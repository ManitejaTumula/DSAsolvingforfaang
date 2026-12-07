class Solution:
    def isAnagram(self,first:str,second:str) -> bool:
        if len(first)!=len(second):
            return False
        return sorted(first)==sorted(second)


    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups:list[list[str]]=[]

        for word in strs:
            placed=False
            for group in groups:
                if self.isAnagram(word,group[0]):
                    group.append(word)
                    placed=True
                    break
            if not placed:
                groups.append([word])
        return groups
