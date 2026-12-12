class Solution(object):
    def maxProduct(self, nums):
        first=0
        second=0
        for i in nums:
            value=abs(i)
            if value>first:
                second=first
                first=value
            elif value>second:
                second=value
        return first*second*100000