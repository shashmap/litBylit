class Solution(object):
    def balancedStringSplit(self, s):
        """
        :type s: str
        :rtype: int
        """
        count=nor=nol=0
        n=len(s)
        for i in range(n):
            if s[i]=='R':
                nor+=1
            else:
                nol+=1
            if nor==nol:
                count+=1
        return count