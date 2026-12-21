class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        a=s.split()
        n=len(a)
        r=a[n-1]
        t=len(r)
        return t