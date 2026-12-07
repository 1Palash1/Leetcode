class Solution(object):
    def mergeAlternately(self, word1, word2):
        ans=""
        i=0
        while i<min(len(word1),len(word2)):
            ans+=word1[i]
            ans+=word2[i]
            i+=1
        if len(word1)>len(word2):
            ans+=word1[i:]
        elif len(word2)>len(word1):
            ans+=word2[i:]
        return ans