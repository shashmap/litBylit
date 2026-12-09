class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtype: str
        """
        d=set()
        
        for i in s:
            if i in d:
                return i
            d.add(i)

        return -1
        
        