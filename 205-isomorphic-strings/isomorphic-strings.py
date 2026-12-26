class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        x=set(zip(s,t))
        return len(x)==len(set(s))==len(set(t))


