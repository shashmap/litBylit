class Solution(object):
    def largestTriangleArea(self, points):
        """
        :type points: List[List[int]]
        :rtype: float
        """
        def area(p1,p2,p3):
            return abs(p1[0]*(p2[1]-p3[1]) +
                       p2[0]*(p3[1]-p1[1]) +
                       p3[0]*(p1[1]-p2[1])) / 2.0
        return max(area(*traingle) for traingle in itertools.combinations(points, 3))