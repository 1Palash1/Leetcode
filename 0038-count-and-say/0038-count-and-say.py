class Solution(object):
    def countAndSay(self, n):
        res="1"
        for i in range(1,n):
            res=self.buildNext(res)
        return res
    def buildNext(self,s):
        result=""
        count=1
        for i in range(1,len(s)):
            if s[i]==s[i-1]:
                count+=1
            else:
                result+=str(count)+s[i-1]
                count=1
        result+=str(count)+s[-1]
        return result