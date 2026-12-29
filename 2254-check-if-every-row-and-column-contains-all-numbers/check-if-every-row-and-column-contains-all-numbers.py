class Solution(object):
    def checkValid(self, matrix):
        r = len(matrix)

        for i in range(r):
            row = []
            col = []

            for j in range(r):
                row.append(matrix[i][j])
                col.append(matrix[j][i])

            if len(set(row)) != r or len(set(col)) != r:
                return False

        return True