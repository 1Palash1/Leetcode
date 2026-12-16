class Solution(object):
    def checkSubarraySum(self, nums, k):
        if not nums:
            return False
        pref=0
        rem_map={0:-1}
        for i,num in enumerate(nums):
            pref+=num
            remainder=pref%k
            if remainder in rem_map:
                if i-rem_map[remainder]>1:
                    return True
            else:
                rem_map[remainder]=i
        return False