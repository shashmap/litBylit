class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        s=set()
        for u,v in edges:
            s.add(v)
        ans=[]
        for i in range(n):
            if i not in s:
                ans.append(i)
        return ans
        