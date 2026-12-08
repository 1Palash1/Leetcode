class Solution(object):
    def findMaxAverage(self, nums, k):
        subarr=nums[:k]
        currsum=sum(subarr)
        ans=currsum
        for i in range(k,len(nums)):
            currsum=currsum-nums[i-k]+nums[i]
            ans=max(ans,currsum)
        return float(ans)/k