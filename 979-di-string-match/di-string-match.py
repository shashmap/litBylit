class Solution(object):
    def diStringMatch(self, s):
        """
        :type s: str
        :rtype: List[int]
        """
        low=0
        high=len(s)
        ans=[]
        for i in range(len(s)):
            if s[i] == 'I':
                ans.append(low)
                low += 1

            elif s[i] == 'D':
                ans.append(high)
                high -= 1

        ans.append(low)
        return ans