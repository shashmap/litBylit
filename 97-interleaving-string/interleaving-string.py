class Solution(object):
    def isInterleave(self, s1, s2, s3):
        """
        :type s1: str
        :type s2: str
        :type s3: str
        :rtype: bool
        """
        
        if len(s1)+ len(s2)!=len(s3):
            return False
        dp=[[False for i in range(len(s2)+1)]for j in range(len(s1)+1)]
        dp[-1][-1]=True
        for i in range(len(s1),-1,-1):
            for j in range(len(s2),-1,-1):
                if i<len(s1) and s1[i]==s3[i+j]:
                    dp[i][j]=dp[i][j] or dp[i+1][j]
                if j<len(s2) and s2[j]==s3[i+j]:
                    dp[i][j] = dp[i][j] or dp[i][j+1]
        return dp[0][0]
            

        