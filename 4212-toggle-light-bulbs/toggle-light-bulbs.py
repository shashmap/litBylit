class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        arr=[]
        for i in range(len(bulbs)):
            if bulbs[i] in arr:
                arr.remove(bulbs[i])
            else:
                arr.append(bulbs[i])
        return sorted(arr)