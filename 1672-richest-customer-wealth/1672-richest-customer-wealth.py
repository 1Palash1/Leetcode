class Solution(object):
    def maximumWealth(self, accounts):
        max_sum=0
        for i in accounts:
            sum1=sum(i)
            max_sum=max(sum1,max_sum)
        return max_sum