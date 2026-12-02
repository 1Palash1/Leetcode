class Solution(object):
    def arraySign(self, nums):
        if 0 in nums:
            return 0
        nega=[]
        for i in nums:
            if i<0:
                nega.append(i)
        if len(nega)%2==0:
            return 1
        else:
            return -1