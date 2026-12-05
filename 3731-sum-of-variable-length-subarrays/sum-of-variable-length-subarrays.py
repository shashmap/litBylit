class Solution(object):
    def subarraySum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res=0
        
        for i in range(len(nums)):

            res += sum(nums[max(0,i-nums[i]):i+1])

        return res

        