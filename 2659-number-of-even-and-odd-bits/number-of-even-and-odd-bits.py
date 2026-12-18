class Solution(object):
    def evenOddBit(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        ans=[0,0]
        for i in range(n):
            
            if n & (1 << i):
                if i % 2 == 0:
                    ans[0] += 1
                else:
                    ans[1] += 1

        return ans