class Solution(object):
    def multiply(self, num1, num2):
        if num1=='0' or num2=='0':
            return '0'
        m=len(num1)
        n=len(num2)
        res=[0]*(m+n)
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                a=ord(num1[i])-ord('0')
                b=ord(num2[j])-ord('0')
                mul=a*b+res[i+j+1]
                res[i+j+1]=mul%10
                res[i+j]+=mul//10
        return ''.join(map(str,res)).lstrip('0') or '0'