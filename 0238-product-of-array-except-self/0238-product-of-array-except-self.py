class Solution(object):
    def productExceptSelf(self, nums):
        n=len(nums)
        lProd=[1]*n
        rProd=[1]*n
        res=[0]*n

        for i in range(1,n):
            lProd[i]=lProd[i-1]*nums[i-1]
        for i in range(n-2,-1,-1):
            rProd[i]=rProd[i+1]*nums[i+1]
        for i in range(n):
            res[i]=lProd[i]*rProd[i]
        return res