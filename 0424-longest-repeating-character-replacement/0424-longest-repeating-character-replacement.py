class Solution(object):
    def characterReplacement(self, s, k):
        n=len(s)
        freq=[0]*26
        maxLen,maxFreq,left,right=0,0,0,0
        while right<n:
            ch=s[right]
            freq[ord(ch)-ord('A')]+=1
            maxFreq=max(maxFreq, freq[ord(ch)-ord('A')])
            if right-left+1-maxFreq>k:
                freq[ord(s[left])-ord('A')]-=1
                left+=1
            maxLen=max(maxLen,right-left+1)
            right+=1
        return maxLen