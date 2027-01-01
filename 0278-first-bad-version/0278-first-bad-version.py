class Solution(object):
    def firstBadVersion(self, n):
        a=1
        b=n
        while a<b:
            mid=(a+b)//2
            if isBadVersion(mid):
                b=mid
            else:
                a=mid+1
        return a