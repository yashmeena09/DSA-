class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        x=s.split()
        if len(x)!=len(pattern): 
            return False
        return len(set(x))==len(set(pattern))==len(set(zip(x,pattern)))    