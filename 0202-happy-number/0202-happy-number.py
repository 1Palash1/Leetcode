class Solution(object):
    def isHappy(self, n):
        if n==1 or n==7:
            return True
        elif n<10:
            return False
        else:
            sum1=0
            while(n>0):
                temp=n%10
                sum1+=temp*temp
                n//=10
            return self.isHappy(sum1)