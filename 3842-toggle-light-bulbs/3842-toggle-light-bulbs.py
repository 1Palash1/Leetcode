class Solution(object):
    def toggleLightBulbs(self, bulbs):
        on=[False]*101
        for bulb in bulbs:
            on[bulb]=not on[bulb]
        res=[i for i in range(1,101) if on[i]]
        return res