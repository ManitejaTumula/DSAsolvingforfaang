class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mlen=0
        for i in range(len(s)):
            seen=set()
            for j in range(i,len(s)):
                if s[j] in seen:
                    break
                seen.add(s[j])
                mlen = max(mlen, j - i + 1)
        return mlen

       
        
