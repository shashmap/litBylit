class Solution(object):
    def sortEvenOdd(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        odd_values = [nums[i] for i in range(len(nums)) if i % 2 == 1]
        even_values = [nums[i] for i in range(len(nums)) if i % 2 == 0]
        
        odd_values.sort(reverse=True)
        even_values.sort()
        
        for i in range(len(nums)):
            if i % 2 == 1:
                nums[i] = odd_values.pop(0)
            else:
                nums[i] = even_values.pop(0)
        
        return nums