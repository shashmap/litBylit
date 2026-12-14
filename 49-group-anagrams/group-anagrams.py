from collections import defaultdict
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        a=defaultdict(list)
        for s in strs:
            a[tuple(sorted(s))].append(s)
        return a.values()