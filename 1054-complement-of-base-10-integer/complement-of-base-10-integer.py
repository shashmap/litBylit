class Solution(object):
    def bitwiseComplement(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n==0:
            return 1
        if n==1:
            return 0    
        n1=1
        while n1<=n:
            n1*=2
        return n1-1-n