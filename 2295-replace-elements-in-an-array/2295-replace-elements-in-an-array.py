class Solution:
    def arrayChange(self,nums,operations):
        pos = {}
        for i, num in enumerate(nums):
            pos[num]=i
        for old_val, new_val in operations:
            ind=pos.pop(old_val)
            nums[ind]=new_val
            pos[new_val]=ind
        return nums