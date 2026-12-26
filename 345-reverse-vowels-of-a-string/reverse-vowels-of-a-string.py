class Solution:
    def reverseVowels(self, s: str) -> str: 
        n=list(s)
        l=0 
        r=len(n)-1 
        v=set('aeiouAEIOU')
        while l<r: 
            if n[l] in v: 
                if n[r] in v: 
                    n[l],n[r]=n[r],n[l] 
                    l+=1 
                r-=1 
            if n[l] not in v: 
                l+=1 
        return ''.join(n)                
 