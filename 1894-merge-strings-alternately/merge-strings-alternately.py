class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
         r=''
         for i in range(max(len(word1),len(word2))): 
            if i<len(word1): 
                r+=word1[i]
            if i<len(word2): 
               r+=word2[i] 
         return r             


