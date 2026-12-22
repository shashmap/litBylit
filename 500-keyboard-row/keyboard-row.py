class Solution(object):
    def findWords(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        res=[]
        for i in range(len(words)):
            if all(c.lower() in "qwertyuiop" for c in words[i]):
                res.append(words[i])
            elif all(c.lower() in "asdfghjkl" for c in words[i]):
                res.append(words[i])
            elif all(c.lower() in "zxcvbnm" for c in words[i]):
                res.append(words[i])
        return res