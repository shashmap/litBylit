class Solution(object):
    def findKDistantIndices(self, nums, key, k):
        """
        :type nums: List[int]
        :type key: int
        :type k: int
        :rtype: List[int]
        """
        res=[]
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[j]==key:
                    if abs(i-j)<=k :
                        res.append(i)
                        break
        return res
        