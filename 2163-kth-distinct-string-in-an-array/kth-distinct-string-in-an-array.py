class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        count=0
        d=[]
        for i in arr:
            if arr.count(i)==1:
                count+=1
                d.append(i)
            if count==k:
                return d[-1]
                
        return ""