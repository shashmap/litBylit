class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        for i in range(len(words)):

            if s == ''.join(words[:i+1]):
                    return True
        return False