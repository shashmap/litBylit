class Solution(object):
    def canAliceWin(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        sumS,sumD=0,0
        for num in nums:
            if num<10:
                sumS+=num
            else:
                sumD+=num
        return sumS!=sumD