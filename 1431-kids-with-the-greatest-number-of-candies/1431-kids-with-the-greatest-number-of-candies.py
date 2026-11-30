class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        maxcandy=max(candies)
        res=[]
        for i in candies:
            if i+extraCandies>=maxcandy:
                res.append(True)
            else:
                res.append(False)
        return res