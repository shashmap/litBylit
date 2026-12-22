class Solution(object):
    def reverseOnlyLetters(self, s):
        """
        :type s: str
        :rtype: str
        """
        rev = [i for i in s if i.isalpha()]
        rev = rev[::-1]
        res = ""

        for i in s:
            if i.isalpha():
                res+=rev.pop(0)
            else:
                res += i

        return res