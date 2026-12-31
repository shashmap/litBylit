class Solution(object):
    def distinctIntegers(self, n):
        """
        :type n: int
        :rtype: int
        """
        for i in range(n):
            if n==1:
                return 1
            else:
                return n-1