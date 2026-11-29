class Solution(object):
    def grayCode(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        result=[]
        num=1<<n
        for i in range(num):
            result.append(i^(i>>1))
        return result