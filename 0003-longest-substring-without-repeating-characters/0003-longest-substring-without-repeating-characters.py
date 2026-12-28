class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        ml=0
        seen=set()
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l+=1
            if s[r] not in seen:
                seen.add(s[r])
                cl=r-l+1
            ml=max(ml,cl)
        return ml

                

       
        
