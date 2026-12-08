class Solution(object):
    def minimumAverageDifference(self, nums):
        n=len(nums)
        totalSum=sum(nums)
        currsum=0
        mindiff=float('inf')
        ans=0
        for i in range(n):
            currsum+=nums[i]
            avg1=currsum//(i+1)
            avg2=0 if (n-i-1)==0 else (totalSum-currsum)//(n-i-1)
            diff=abs(avg1-avg2)
            if diff<mindiff:
                mindiff=diff
                ans=i
        return ans