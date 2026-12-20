class Solution(object):
    def minimumAbsDifference(self, arr):
        """
        :type arr: List[int]
        :rtype: List[List[int]]
        """
        mini=99999999999
        arr.sort()
        a=[]
        for i in range(len(arr)-1):
            mini=min(arr[i+1]-arr[i],mini)
        for i in range(len(arr)-1):
            d=arr[i+1]-arr[i]
            if d==mini:
                a.append([arr[i],arr[i+1]])

        return a        