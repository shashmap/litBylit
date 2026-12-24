class Solution(object):
    def minimumSumSubarray(self, nums, l, r):
        """
        :type nums: List[int]
        :type l: int
        :type r: int
        :rtype: int
        """
        min_sum = float('inf')

        n=len(nums)
        for length in range(l,r+1):
            current_sum =sum(nums[:length])
            if current_sum >0:
                min_sum=min(min_sum,current_sum )
            for i in range(length,n):
                current_sum+=nums[i]-nums[i-length]
                if current_sum >0:
                    min_sum=min(min_sum,current_sum )
        return min_sum if min_sum != float('inf') else -1
 