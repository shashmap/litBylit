class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d1=[]
        d2=[]
        for idx in s:
            d1.append(s.index(idx))
        for idx in t:
            d2.append(t.index(idx))
        if d1==d2:
            return True
        return False