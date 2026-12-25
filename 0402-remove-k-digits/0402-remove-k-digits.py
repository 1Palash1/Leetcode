class Solution(object):
    def removeKdigits(self, num, k):
        p=[]
        for i in num:
            while k and p and p[-1]>i:
                p.pop()
                k-=1
            p.append(i)
        p=p[:len(p)-k]
        return ''.join(p).lstrip('0') or '0'