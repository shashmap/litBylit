class Solution(object):
    def toGoatLatin(self, sentence):
        """
        :type sentence: str
        :rtype: str
        """
        res=""
        words=sentence.split()
        for i in range(len(words)):
            word=words[i]
            if word[0] in "aeiouAEIOU":
                word = word + "ma"
            else:
                word = word[1:] + word[0] + "ma"
            word=word+"a"*(i+1)
            res=res+word+" "
        return res.strip()
