class Solution(object):
    def longestSubarray(self, nums):
        ans,prev,keep,changed=1,0,1,1
        for i in range(1,len(nums)):
            order=nums[i]>=nums[i-1]
            nextChange=changed+1 if order else 2
            if i>=2 and nums[i]>=nums[i-2]:
                nextChange=max(nextChange,prev+2)
            ans=max(ans,keep+1,nextChange)
            prev=keep
            keep=keep+1 if order else 1
            changed=nextChange
        return ans