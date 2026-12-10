class Solution(object):
    def readBinaryWatch(self, turnedOn):
        """
        :type turnedOn: int
        :rtype: List[str]
        """
        ans=[]
        num2bits=[bin(i).count("1") for i in range(60)]
        for h in range(12):
            hb=num2bits[h]
            for m in range(60):
                mb=num2bits[m]
                if hb+mb==turnedOn:
                    if m < 10:
                        ans.append(str(h) + ":0" + str(m))
                    else:
                        ans.append(str(h) + ":" + str(m))        
        return ans