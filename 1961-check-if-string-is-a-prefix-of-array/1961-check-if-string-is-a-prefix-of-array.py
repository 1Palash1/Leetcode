class Solution(object):
    def isPrefixString(self, s, words):
        n,m=len(s),len(words)
        i,j=0,0
        while i<n and j<m:
            for ch in words[j]:
                if i>=n or s[i]!=ch:
                    return False
                i+=1
            j+=1
        return i==n