class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        """
        :type paragraph: str
        :type banned: List[str]
        :rtype: str
        """
        ban=set(banned)
        count={}
        for ch in string.punctuation:
            paragraph = paragraph.replace(ch, " ")


        words = paragraph.lower().split()

        for i in range(len(words)):
            if words[i] not in ban:
                if words[i] in count:
                    count[words[i]] += 1
                else:
                    count[words[i]] = 1
        return max(count, key=count.get)