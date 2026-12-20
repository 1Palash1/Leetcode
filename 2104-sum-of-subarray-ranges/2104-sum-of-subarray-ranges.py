class Solution(object):
    def subArrayRanges(self, nums):
        ans=0
        for l,first in enumerate(nums):
            low=high=first
            for r in range(l+1,len(nums)):
                low=min(low,nums[r])
                high=max(high,nums[r])
                ans+=high-low
        return ans