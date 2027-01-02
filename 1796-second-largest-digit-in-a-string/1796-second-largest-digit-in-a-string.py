class Solution:
    def secondHighest(self, s: str) -> int:
        secondlarge=-1
        large=-1
        for char in s:
            if char.isdigit():
                num=int(char)
                if num > large:
                    secondlarge=large
                    large=num
                elif num > secondlarge and num!=large:
                    secondlarge=num
        return secondlarge
            

        