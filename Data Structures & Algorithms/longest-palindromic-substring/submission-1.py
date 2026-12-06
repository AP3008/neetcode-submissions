class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Treat every letter like the middle and move out. using a sliding window technique, whenever we have a non palindrome we move i. 

        res = ""
        maxLength = 0
        for i in range(len(s)):
            # for odd cases, for even we need to move r up by one 
            r = l = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r-l+1 > maxLength:
                    maxLength = r-l+1
                    res = s[l:r+1]
                r+=1 
                l-=1
            
            r = i+1
            l = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r-l+1 > maxLength:
                    maxLength = r-l+1
                    res = s[l:r+1]
                r+=1 
                l-=1

        return res 