class Solution:
    def firstUniqChar(self, s: str) -> int:
        d=[0]*26 
        for i in range(len(s)): 
            d[ord(s[i])-ord('a')]+=1 
        for i in range(len(s)): 
            if d[ord(s[i])-ord('a')]==1:
                return i 
        return -1         

    
