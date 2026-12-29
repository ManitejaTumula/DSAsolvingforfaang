class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq=[0] * 26
        left=0
        maxfreq=0
        maxlen=0
        for right in range(len(s)):
            idex =ord(s[right])-ord('A')
            freq[idex]+=1
            maxfreq=max(maxfreq,freq[idex])
            while (right-left+1)-maxfreq > k:
                leftidex =ord(s[left])-ord('A')
                freq[leftidex]-=1
                left+=1
            maxlen = max(maxlen, right - left + 1)
        return maxlen

