class Solution(object):
    def minMovesToSeat(self, seats, students):
        """
        :type seats: List[int]
        :type students: List[int]
        :rtype: int
        """
        sum=0
        seats.sort()
        students.sort()

        for i in range(len(students)):
            
                sum+=abs(students[i]-seats[i])
        return sum
