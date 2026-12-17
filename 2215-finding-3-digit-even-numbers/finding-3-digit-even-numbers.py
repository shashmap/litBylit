class Solution(object):
    def findEvenNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        count=Counter(digits)
        res=[]       
        for num in range(100, 1000, 2):
            
            a = num // 100
            b = (num // 10) % 10
            c = num % 10
            temp=Counter([a,b,c])
            if all(temp[d]<=count[d] for d in temp):
                res.append(num)
        return res