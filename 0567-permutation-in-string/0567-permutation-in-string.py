from collections import Counter
class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n=len(s1)
        need=Counter(s1)
        target=Counter(s2[:n])
        if target==need:
            return True
        for i in range(n,len(s2)):
            target[s2[i]]+=1
            left=s2[i-n]
            target[left]-=1
            if target[left]==0:
                del target[left]
            if target == need:
                return True
        return False
            
            


            

            
          