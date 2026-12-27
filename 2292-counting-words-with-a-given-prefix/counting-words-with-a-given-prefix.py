class Solution(object):
    def prefixCount(self, words, pref):
        """
        :type words: List[str]
        :type pref: str
        :rtype: int
        """
        x=len(pref)
        count=0
        for i in  words:
            if pref==i[:x]:
                count+=1
        return(count)