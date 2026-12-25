class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        leftsum=[]
        for i in range(len(nums)):
            leftsum.append( sum(nums[:i+1]))

        return leftsum