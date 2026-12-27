class Solution(object):
    def countPrefixes(self, words, s):
        """
        :type words: List[str]
        :type s: str
        :rtype: int
        """
        count=0
        for i in range(len(words)):

            if s.startswith(words[i]):
                    count+=1
        return count