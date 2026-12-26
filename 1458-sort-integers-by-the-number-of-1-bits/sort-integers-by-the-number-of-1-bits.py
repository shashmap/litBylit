class Solution(object):
    def sortByBits(self, arr):
        ans = []

        for i in range(len(arr)):
            count = bin(arr[i]).count('1')
            ans.append((count, arr[i]))

        ans.sort()

        return [x[1] for x in ans]