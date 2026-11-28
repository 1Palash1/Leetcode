class Solution(object):
    def subsetsWithDup(self, nums):
        res=[]
        nums.sort()

        def bkt(i,subset):
            if i==len(nums):
                res.append(subset[:])
                return
#include
            subset.append(nums[i])
            bkt(i+1,subset)
            subset.pop()
#not include
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            bkt(i+1,subset)
            
        bkt(0,[])
        return res