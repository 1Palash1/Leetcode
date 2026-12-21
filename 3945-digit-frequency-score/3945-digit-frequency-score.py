class Solution(object):
    def digitFrequencyScore(self, n):
        num=str(n)
        hashl=[0]*10
        for i in num:
            hashl[int(i)]+=1
        ans=0
        s1=set(num)
        l1=list(s1)
        for i in l1:
            i=int(i)
            number=i*hashl[i]
            ans+=number
        return ans