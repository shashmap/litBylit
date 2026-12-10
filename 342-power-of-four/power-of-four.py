class Solution(object):
    def isPowerOfFour(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n<=0:
            return False
        return bin(n).count('1')==1 and (bin(n).count('0') - 1) % 2 == 0