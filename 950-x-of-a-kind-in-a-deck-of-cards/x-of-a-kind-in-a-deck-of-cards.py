from collections import Counter
from fractions import gcd
class Solution(object):
    def hasGroupsSizeX(self, deck):
        """
        :type deck: List[int]
        :rtype: bool
        """
        return reduce(gcd,Counter(deck).values()) != 1
