class Solution:
    def reverseWords(self, s: str) -> str:
        a=s.split()
        a.reverse()
        s=" ".join(a)
        return s 