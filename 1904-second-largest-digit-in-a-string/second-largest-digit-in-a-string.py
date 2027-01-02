class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        s=set(s)
        d=[]
        for ch in s:
            if ch.isdigit()==True:
                d.append(ch)
        if len(d)<=1:
            return -1

        else:
            d.sort()
            return int(d[-2])