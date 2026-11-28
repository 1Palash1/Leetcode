
class Solution(object):
    def assignUmbrella(self, rain):
        res=[]
        alice=0
        bob=0
        n=len(rain)
        for i in range(n):
            if rain[i]==0:
                res.append("None")
            elif i<n-1 and rain[i+1]==1:
                if alice<=bob:
                    res.append("Alice")
                    alice+=1
                else:
                    res.append("Bob")
                    bob+=1
            else:
                res.append("Bob")
                bob+=1
        return res