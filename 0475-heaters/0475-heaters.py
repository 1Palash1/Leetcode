class Solution(object):
    def findRadius(self, houses, heaters):
        houses.sort()
        heaters.sort()
        radius=0
        for i in houses:
            left,right=0,len(heaters)-1
            while left<right:
                mid=(left+right)//2
                if heaters[mid]<i:
                    left=mid+1
                else:
                    right=mid
            dist=abs(heaters[left]-i)
            if left>0:
                dist=min(dist,abs(heaters[left-1]-i))
            radius=max(radius,dist)
        return radius